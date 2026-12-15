/*
 * Writes the Game Collection cover of a partition, as bn reads it from /opt0/covers/<partition>.tm2.
 * tim2cover.c and tim2cover.h are bn's own encoder, copied unchanged from open-bn (src/image).
 *
 * Usage: mkcover <ctime> <output.tm2> < pixels
 *   pixels: 256x256 RGBA, 8 bits per channel (ImageMagick's rgba:-)
 *   ctime:  16 hex digits, the 8 bytes at offset 0x50 of the partition's APA header
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "tim2cover.h"

#define SIZE 256

int main(int argc, char **argv)
{
    static unsigned char rgba[SIZE * SIZE * 4];
    unsigned char ctime[8];
    unsigned char *file;
    int size, i;
    FILE *out;

    if (argc != 3) {
        fprintf(stderr, "Usage: %s <ctime> <output.tm2> < pixels\n", argv[0]);
        return EXIT_FAILURE;
    }
    if (strlen(argv[1]) != 16 || strspn(argv[1], "0123456789abcdefABCDEF") != 16) {
        fprintf(stderr, "Error: bad ctime: %s\n", argv[1]);
        return EXIT_FAILURE;
    }
    for (i = 0; i < 8; i++)
        sscanf(argv[1] + 2 * i, "%2hhx", &ctime[i]);

    if (fread(rgba, sizeof(rgba), 1, stdin) != 1) {
        fprintf(stderr, "Error: expected %dx%d RGBA pixels on stdin\n", SIZE, SIZE);
        return EXIT_FAILURE;
    }
    // Alpha to the GS scale (0x80 opaque), as bn's decoder leaves it
    for (i = 0; i < SIZE * SIZE; i++)
        rgba[4 * i + 3] = (rgba[4 * i + 3] + 1) >> 1;

    if (Tim2CoverEncode(rgba, SIZE, SIZE, ctime, &file, &size) != 0) {
        fprintf(stderr, "Error: failed to encode the cover\n");
        return EXIT_FAILURE;
    }
    out = fopen(argv[2], "wb");
    if (out == NULL || fwrite(file, size, 1, out) != 1 || fclose(out) != 0) {
        fprintf(stderr, "Error: failed to write %s\n", argv[2]);
        return EXIT_FAILURE;
    }
    return EXIT_SUCCESS;
}
