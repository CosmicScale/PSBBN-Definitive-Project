# SPDX-License-Identifier: GPL-3.0-or-later
"""Keep the end of the APA chain aligned to 128 MB, or bn reports no free space.

  capacity  print how many launcher partitions fit (read only)
  prepare   relink dropped free partitions and remove the old padding
  pad       relink again, then end the chain with __pad

Only pfsshell creates and removes partitions. This script writes the disk only
to relink the free partitions that HDL Dump modify_header drops from the chain."""
import os
import signal
import struct
import subprocess
import sys
from typing import NamedTuple

MIB = 2048  # 512-byte sectors
ALIGN = 0x40000
UNIT = 8 * MIB
PAD = b"__pad"
TEMP = b"__psbbn_pad_tmp_"
MARKER = b"PSBBN_GAME_INSTALLER_PAD_V1"


class Part(NamedTuple):
    name: bytes
    size: int
    kind: int
    flags: int
    total: int


def check(ok, message):
    if not ok:
        raise ValueError(message)


def checksum(h):
    return sum(struct.unpack_from("<255I", h, 4)) & 0xffffffff


def read_header(disk, sector):
    disk.seek(sector * 512)
    h = disk.read(1024)
    ok = len(h) == 1024 and h[4:8] == b"APA\0" and checksum(h) == struct.unpack_from("<I", h)[0]
    return h if ok else None


def read_apa(device, limit):
    # Walk in physical order. bn sums every entry, free ones included, so the
    # chain must cover the disk without holes up to its last extent.
    parts, gaps = {}, []
    end = prev = 0
    with open(device, "rb", buffering=0) as disk:
        while True:
            h = read_header(disk, end)
            check(h, f"Bad APA header at {end}")
            nxt, back = struct.unpack_from("<II", h, 8)
            start, size, kind, flags, count = struct.unpack_from("<IIHHI", h, 64)
            name = h[16:48].split(b"\0", 1)[0]
            if end == 0:
                check(name == b"__mbr", "Missing APA MBR")
                last = back
                if h[224:232] == b"APAJ-A2\0":
                    # First MBR partition length, excluding the gap before it.
                    limit = min(limit, struct.unpack_from("<I", h, 458)[0])
            else:
                check(back == prev, f"Bad APA backlink at {end}")
            check(start == end and size and count <= 64, f"Invalid APA extent at {end}")
            subs = struct.unpack_from(f"<{2 * count}I", h, 512)[1::2]
            parts[start] = Part(name, size, kind, flags, size + sum(subs))
            prev, end = start, end + size
            if not nxt:
                break
            # modify_header unlinks __empty entries but leaves their headers
            # on disk. Accept the hole only if those headers tile it exactly.
            orphans = []
            while end < nxt:
                h = read_header(disk, end)
                start, size, kind, flags = struct.unpack_from("<IIHH", h, 64) if h else (0, 0, 1, 0)
                check(start == end and not kind and not flags and size >= UNIT
                      and size & (size - 1) == 0 and start % size == 0 and end + size <= nxt,
                      f"Gap at {end} without a free APA header")
                parts[start] = Part(b"__empty", size, 0, 0, size)
                orphans.append(start)
                end += size
            if orphans:
                gaps.append([prev, *orphans, nxt])
            check(nxt == end, f"Gap or loop at {prev}")
    check(last == prev, "Broken APA tail")
    return parts, gaps, end, limit - limit % ALIGN


class Disk:
    def __init__(self, device, mib, shell):
        self.device, self.shell = device, shell
        if os.path.isfile(device):
            sectors = os.path.getsize(device) // 512
        else:
            sectors = int(subprocess.check_output(["blockdev", "--getsz", device]))
        # pfsshell reports the last LBA, and may silently shorten mkpart
        # when the requested partition would end exactly at the disk size.
        self.limit = min(mib * MIB, sectors - 1)
        self.refresh()

    def refresh(self):
        self.parts, self.gaps, self.end, self.limit = read_apa(self.device, self.limit)

    def holes(self):
        return sorted((p.size for p in self.parts.values() if not p.kind), reverse=True)

    def relink(self):
        # Put the dropped __empty entries back between their neighbours.
        if not self.gaps:
            return
        with open(self.device, "r+b", buffering=0) as disk:
            for chain in self.gaps:
                for i, sector in enumerate(chain):
                    disk.seek(sector * 512)
                    h = bytearray(disk.read(1024))
                    if i:
                        struct.pack_into("<I", h, 12, chain[i - 1])
                    if i < len(chain) - 1:
                        struct.pack_into("<I", h, 8, chain[i + 1])
                    struct.pack_into("<I", h, 0, checksum(h))
                    disk.seek(sector * 512)
                    disk.write(h)
            os.fsync(disk.fileno())
        print(f"Relinked {sum(len(c) - 2 for c in self.gaps)} free APA entries", file=sys.stderr)
        self.refresh()
        check(not self.gaps, "APA relink failed")

    def run(self, commands):
        data = b"device " + self.device.encode() + b"\n" + commands + b"\nexit\n"
        result = subprocess.run([self.shell], input=data, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=600)
        if result.returncode or b"Exit code is" in result.stdout + result.stderr:
            raise ValueError((result.stdout + result.stderr).decode(errors="replace"))
        return result.stdout

    def reserved(self):
        names = {}
        for p in self.parts.values():
            if p.name == PAD or p.name.startswith(TEMP):
                check(p.kind == 0x100 and not p.flags and p.name not in names and
                      (p.name == PAD or p.name[len(TEMP):].isdigit()), "Conflicting APA padding name")
                names[p.name] = p.total
        return names

    def owned(self):
        # A reserved name alone never authorizes rmpart, even after a crash.
        names = self.reserved()
        for name in names:
            listing = self.run(b"mount " + name + b"\nls\ncd " + MARKER + b"\nls\numount")
            check(listing.splitlines()[-5:] == [b"./", b"../", MARKER + b"/", b"./", b"../"],
                  f"Unrecognized contents in {name!r}, refusing removal")
        return names

    def remove(self, names):
        if names:
            self.run(b"\n".join(b"rmpart " + n for n in names))
            self.refresh()
            check(not any(p.name in names for p in self.parts.values()), "APA partition removal failed")

    def capacity(self):
        # Launchers and padding are replaced on every run. One slot stays
        # free so the padding always fits after the last launcher.
        launchers = sum(p.total for p in self.parts.values()
                        if p.name.startswith(b"PP.") and not p.flags and p.total == UNIT)
        free = max(0, self.limit - self.end) + sum(self.holes())
        return max(0, (free + launchers + sum(self.reserved().values())) // UNIT - 1)

    def pad(self):
        check(not self.reserved(), "Padding already exists")
        end = self.end
        # Always end with the padding: pfsd only unlinks the last partition,
        # so deleting games in bn can never move an aligned end.
        gap = -end % ALIGN or ALIGN
        check(end + gap <= self.limit, "No room for APA padding")
        # Fill every hole first, or pfsshell would put the padding in one.
        holes = self.holes()
        temps = [TEMP + b"%d" % i for i in range(len(holes))]
        self.run(b"\n".join(b"mkpart %s %dM PFS\nmount %s\nmkdir %s\numount" %
                            (name, size // MIB, name, MARKER)
                            for name, size in zip(temps + [PAD], holes + [gap])))
        self.refresh()
        check(self.end == end + gap and all(p.kind for p in self.parts.values())
              and self.reserved().get(PAD) == gap,
              f"Unexpected APA layout after padding: end={self.end}, expected={end + gap}")
        self.remove(temps)
        check(self.end == end + gap and not self.end % ALIGN,
              f"APA alignment failed: end={self.end}, expected={end + gap}")
        print(f"APA padding={gap // MIB} MiB, end={self.end} sectors", file=sys.stderr)


def main(action, device, mib, shell):
    disk = Disk(device, int(mib), shell)
    if action == "capacity":
        print(disk.capacity())
        return
    disk.relink()
    if action == "prepare":
        disk.remove(disk.owned())
    elif action == "pad":
        disk.pad()
    else:
        raise ValueError(f"Unknown action {action}")


if __name__ == "__main__":
    # Ctrl-C must not stop the script between two APA operations.
    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, signal.SIG_IGN)
    try:
        main(*sys.argv[1:])
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(f"APA padding: {error}")
