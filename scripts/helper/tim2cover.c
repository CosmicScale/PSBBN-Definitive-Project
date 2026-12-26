/*
 * Builds the TIM2 file of a cover of the Game Collection archive. The opaque colors are reduced to a
 * palette by median cut on a histogram of 5 bits per channel; the transparent pixels share entry 0 and the
 * partly transparent ones (the rounded corners of a cover) get one entry per level of alpha.
 */

#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include "tim2cover.h"

#define BINS 32768      /* 5 bits per channel */
#define LEVELS 8        /* levels of alpha for the partly transparent pixels */
#define CLEAR 4         /* alpha below this: transparent */
#define OPAQUE 124      /* alpha from this up: opaque */
#define HEADER_SIZE 64  /* file header and picture header */
#define CLUT_SIZE 1024  /* 256 colors of 4 bytes */
#define WORK_SIZE (BINS * (2 + 2 + 2 + 1)) /* histogram, two lists of bins, map */

/* A box of the median cut: bins[start .. start + count) of the present bins, and the pixels in them. */
struct CutBox {
	int start;
	int count;
	unsigned int pixels;
	int axis;   /* channel with the widest range: 0 red, 1 green, 2 blue */
	int range;  /* that range, in 5-bit steps */
};

static inline int binChannel(int bin, int axis)
{
	return (bin >> (10 - 5 * axis)) & 31;
}

/* Sets the axis and range of box from its bins. */
static void measureBox(struct CutBox *box, const unsigned short *bins)
{
	int lo[3] = { 31, 31, 31 };
	int hi[3] = { 0, 0, 0 };
	int i, c, v;

	for (i = box->start; i < box->start + box->count; i++) {
		for (c = 0; c < 3; c++) {
			v = binChannel(bins[i], c);
			if (v < lo[c])
				lo[c] = v;
			if (v > hi[c])
				hi[c] = v;
		}
	}
	box->axis = 0;
	for (c = 1; c < 3; c++)
		if (hi[c] - lo[c] > hi[box->axis] - lo[box->axis])
			box->axis = c;
	box->range = hi[box->axis] - lo[box->axis];
}

/* Sorts the bins of box along its axis (counting sort on 32 values, stable) using tmp. */
static void sortBox(const struct CutBox *box, unsigned short *bins, unsigned short *tmp)
{
	int start[32];
	int i, v, n;

	memset(start, 0, sizeof(start));
	for (i = 0; i < box->count; i++)
		start[binChannel(bins[box->start + i], box->axis)]++;
	for (v = 0, n = 0; v < 32; v++) {
		int c = start[v];

		start[v] = n;
		n += c;
	}
	for (i = 0; i < box->count; i++) {
		unsigned short b = bins[box->start + i];

		tmp[start[binChannel(b, box->axis)]++] = b;
	}
	memcpy(bins + box->start, tmp, box->count * sizeof(unsigned short));
}

/* Splits the opaque colors of hist into at most max boxes, with tmp for nbins bins of sorting; returns how many. */
static int cutBoxes(const unsigned short *hist, unsigned short *bins, int nbins, struct CutBox *boxes, int max,
    unsigned short *tmp)
{
	int n = 1;

	boxes[0].start = 0;
	boxes[0].count = nbins;
	boxes[0].pixels = 0;
	{
		int i;

		for (i = 0; i < nbins; i++)
			boxes[0].pixels += hist[bins[i]];
	}
	measureBox(&boxes[0], bins);
	while (n < max) {
		struct CutBox *box = 0;
		unsigned int best = 0;
		unsigned int half, sum;
		int i, cut;

		/* the box whose pixels are spread the most */
		for (i = 0; i < n; i++) {
			unsigned int score = boxes[i].pixels * (unsigned int)boxes[i].range;

			if (boxes[i].count > 1 && boxes[i].range > 0 && score >= best) {
				best = score;
				box = &boxes[i];
			}
		}
		if (box == 0)
			break;
		sortBox(box, bins, tmp);
		half = box->pixels / 2;
		sum = 0;
		for (cut = 0; cut < box->count - 1; cut++) {
			sum += hist[bins[box->start + cut]];
			if (sum >= half)
				break;
		}
		/* bins [start, start + cut) stay, the rest moves to the new box; when the last bin holds half of the
		   pixels, the loop ends without it and it is the one that moves */
		if (sum >= half)
			cut++;
		boxes[n].start = box->start + cut;
		boxes[n].count = box->count - cut;
		boxes[n].pixels = box->pixels - sum;
		box->count = cut;
		box->pixels = sum;
		measureBox(box, bins);
		measureBox(&boxes[n], bins);
		n++;
	}
	return n;
}

static inline int binOf(const unsigned char *p)
{
	return (p[0] >> 3) << 10 | (p[1] >> 3) << 5 | p[2] >> 3;
}

static inline int distance(const unsigned char *c, int r, int g, int b)
{
	int dr = r - c[0], dg = g - c[1], db = b - c[2];

	return dr * dr + dg * dg + db * db;
}

/*
 * Moves each bin to the nearest of the n colors of clut that have pixels (sum[k][3] != 0), measured from the
 * middle of the bin. A bin leaves its box map[bin] only for a color strictly nearer, and of colors at the same
 * distance takes the first, since ties are common. The colors are visited in order of the channel where they
 * spread the most, outward from the bin; a side stops when that channel alone is farther than the best color
 * so far.
 */
static void moveBins(unsigned char (*clut)[4], unsigned int (*sum)[4], int n, const unsigned short *bins, int nbins,
    unsigned char *map)
{
	unsigned char order[256];
	int from[256];  /* first position in order with a value of at least the index on the axis */
	int lo[3] = { 255, 255, 255 };
	int hi[3] = { 0, 0, 0 };
	int axis = 0;
	int m = 0;
	int i, j, k, c;

	for (k = 0; k < n; k++)
		if (sum[k][3] != 0)
			for (c = 0; c < 3; c++) {
				if (clut[k][c] < lo[c])
					lo[c] = clut[k][c];
				if (clut[k][c] > hi[c])
					hi[c] = clut[k][c];
			}
	for (c = 1; c < 3; c++)
		if (hi[c] - lo[c] > hi[axis] - lo[axis])
			axis = c;
	for (k = 0; k < n; k++) {
		if (sum[k][3] == 0)
			continue;
		for (j = m; j > 0 && clut[order[j - 1]][axis] > clut[k][axis]; j--)
			order[j] = order[j - 1];
		order[j] = (unsigned char)k;
		m++;
	}
	for (i = 0, j = 0; i < 256; i++) {
		while (j < m && clut[order[j]][axis] < i)
			j++;
		from[i] = j;
	}
	for (i = 0; i < nbins; i++) {
		int b = bins[i];
		int r = binChannel(b, 0) * 8 + 4;
		int g = binChannel(b, 1) * 8 + 4;
		int bl = binChannel(b, 2) * 8 + 4;
		int x = binChannel(b, axis) * 8 + 4;
		int own = map[b];
		int bestK = own;
		int bestD = distance(clut[own], r, g, bl);
		int d, dx;

		for (j = from[x]; j < m; j++) {
			k = order[j];
			dx = clut[k][axis] - x;
			if (dx * dx > bestD)
				break;
			d = distance(clut[k], r, g, bl);
			if (d < bestD || (d == bestD && bestK != own && k < bestK)) {
				bestD = d;
				bestK = k;
			}
		}
		for (j = from[x] - 1; j >= 0; j--) {
			k = order[j];
			dx = x - clut[k][axis];
			if (dx * dx > bestD)
				break;
			d = distance(clut[k], r, g, bl);
			if (d < bestD || (d == bestD && bestK != own && k < bestK)) {
				bestD = d;
				bestK = k;
			}
		}
		map[b] = (unsigned char)bestK;
	}
}

/*
 * Reduces the RGBA pixels of a width x height image, at most 256 x 256, to 8-bit indexes and a palette of 256
 * colors, and stores the cover file in *file (malloc, *size bytes): the layout of the cover archive. The work
 * memory is one mapping of 224 KB, given back to the system before returning: it never lands in the heap of the
 * caller, and only the pages used are touched. Alpha is on the GS scale, 0 to 0x80, as bn's decoder leaves it.
 * ctime, when not 0, is the 8-byte creation time of the partition the cover belongs to, stored as it is in the
 * reserved bytes of the file header. Returns 0, or -1 for a bad size or when memory runs out.
 */
int Tim2CoverEncode(const unsigned char *rgba, int width, int height, const unsigned char *ctime, unsigned char **file,
    int *size)
{
	unsigned short *hist;  /* pixels per bin, at most 0xffff */
	unsigned short *bins;
	unsigned short *tmp;
	unsigned char *map;
	unsigned char *out;
	int fileSize;
	struct CutBox boxes[256];
	unsigned int sum[256][4];  /* red, green, blue, pixels */
	unsigned int level[LEVELS][5];  /* red, green, blue, alpha, pixels */
	unsigned char clut[256][4];
	int levelEntry[LEVELS];
	int npix = width * height;
	int nbins = 0;
	int first;  /* first entry of the opaque colors */
	int nboxes = 0;
	int hasClear = 0;
	int i, k, pass;
	unsigned char *pixels;

	if (width <= 0 || height <= 0 || width > 256 || height > 256)
		return -1;
	/* the histogram, two lists of at most BINS bins and the map from bins to boxes, in pages that are zero until
	   written */
	fileSize = HEADER_SIZE + npix + CLUT_SIZE;
	out = (unsigned char *)malloc(fileSize);
	if (out == 0)
		return -1;
	hist = (unsigned short *)mmap(0, WORK_SIZE, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
	if (hist == MAP_FAILED) {
		free(out);
		return -1;
	}
	bins = hist + BINS;
	tmp = bins + BINS;
	map = (unsigned char *)(tmp + BINS);
	memset(level, 0, sizeof(level));
	memset(clut, 0, sizeof(clut));

	for (i = 0; i < npix; i++) {
		const unsigned char *p = rgba + 4 * i;

		if (p[3] < CLEAR) {
			hasClear = 1;
		} else if (p[3] < OPAQUE) {
			unsigned int *l = level[p[3] >> 4];

			l[0] += p[0];
			l[1] += p[1];
			l[2] += p[2];
			l[3] += p[3];
			l[4]++;
		} else {
			unsigned short *h = &hist[binOf(p)];

			if (*h != 0xffff)
				(*h)++;
		}
	}

	/* entry 0 for the transparent pixels, then one per level of alpha, then the opaque colors */
	first = hasClear;
	for (k = 0; k < LEVELS; k++) {
		levelEntry[k] = -1;
		if (level[k][4] != 0) {
			unsigned int n = level[k][4];

			levelEntry[k] = first;
			clut[first][0] = (unsigned char)((level[k][0] + n / 2) / n);
			clut[first][1] = (unsigned char)((level[k][1] + n / 2) / n);
			clut[first][2] = (unsigned char)((level[k][2] + n / 2) / n);
			clut[first][3] = (unsigned char)((level[k][3] + n / 2) / n);
			first++;
		}
	}

	for (i = 0; i < BINS; i++)
		if (hist[i] != 0)
			nbins++;
	if (nbins != 0) {
		for (i = 0, k = 0; i < BINS; i++)
			if (hist[i] != 0)
				bins[k++] = (unsigned short)i;
		nboxes = cutBoxes(hist, bins, nbins, boxes, 256 - first, tmp);
	}

	for (k = 0; k < nboxes; k++)
		for (i = boxes[k].start; i < boxes[k].start + boxes[k].count; i++)
			map[bins[i]] = (unsigned char)k;

	/* the colors of the boxes are the averages of their pixels; then each bin moves to the nearest of those
	   colors and a second pass takes the averages again, writing the final indexes */
	pixels = out + HEADER_SIZE;
	for (pass = 0; pass < 2; pass++) {
		memset(sum, 0, sizeof(sum));
		for (i = 0; i < npix; i++) {
			const unsigned char *p = rgba + 4 * i;

			if (p[3] < CLEAR) {
				pixels[i] = 0;
			} else if (p[3] < OPAQUE) {
				pixels[i] = (unsigned char)levelEntry[p[3] >> 4];
			} else {
				int box = map[binOf(p)];
				unsigned int *s = sum[box];

				s[0] += p[0];
				s[1] += p[1];
				s[2] += p[2];
				s[3]++;
				pixels[i] = (unsigned char)(first + box);
			}
		}
		for (k = 0; k < nboxes; k++) {
			unsigned int n = sum[k][3];
			unsigned char *c = clut[first + k];

			if (n != 0) {
				c[0] = (unsigned char)((sum[k][0] + n / 2) / n);
				c[1] = (unsigned char)((sum[k][1] + n / 2) / n);
				c[2] = (unsigned char)((sum[k][2] + n / 2) / n);
			}
			c[3] = 0x80;
		}
		if (pass == 0)
			moveBins(clut + first, sum, nboxes, bins, nbins, map);
	}
	memcpy(pixels + npix, clut, CLUT_SIZE);

	/* "TIM2", version 4, 16-byte file header, one picture */
	memset(out, 0, HEADER_SIZE);
	memcpy(out, "TIM2", 4);
	out[4] = 4;
	out[6] = 1;
	if (ctime != 0)
		memcpy(out + 8, ctime, 8);
	{
		unsigned char *h = out + 16;
		unsigned int total = 48 + npix + CLUT_SIZE;

		h[0] = total;
		h[1] = total >> 8;
		h[2] = total >> 16;
		h[3] = total >> 24;
		h[4] = CLUT_SIZE & 0xff;
		h[5] = CLUT_SIZE >> 8;
		h[8] = npix;
		h[9] = npix >> 8;
		h[10] = npix >> 16;
		h[12] = 48;          /* header size */
		h[15] = 1;           /* 256 colors */
		h[17] = 1;           /* mipmap levels */
		h[18] = 0x83;        /* 32-bit colors in linear order */
		h[19] = 5;           /* 8-bit indexed */
		h[20] = width;
		h[21] = width >> 8;
		h[22] = height;
		h[23] = height >> 8;
	}

	munmap(hist, WORK_SIZE);
	*file = out;
	*size = fileSize;
	return 0;
}

static unsigned int le(const unsigned char *p, int n)
{
	unsigned int v = 0;

	while (n-- > 0)
		v = v << 8 | p[n];
	return v;
}

/*
 * Whether the size bytes at file have the layout Tim2CoverEncode writes: a picture of 1 to 256 x 1 to 256 with
 * its 256 colors, and nothing else in the file. The pixels, the colors and the ctime are not looked at.
 */
int Tim2CoverCheck(const unsigned char *file, unsigned int size)
{
	const unsigned char *h = file + 16;
	unsigned int w, ht, npix;

	if (size < HEADER_SIZE || memcmp(file, "TIM2", 4) != 0 || file[4] != 4 || file[5] != 0 || le(file + 6, 2) != 1)
		return 0;
	w = le(h + 20, 2);
	ht = le(h + 22, 2);
	if (w < 1 || w > 256 || ht < 1 || ht > 256)
		return 0;
	npix = w * ht;
	return size == HEADER_SIZE + npix + CLUT_SIZE && le(h, 4) == 48 + npix + CLUT_SIZE && le(h + 4, 4) == CLUT_SIZE
	    && le(h + 8, 4) == npix && le(h + 12, 2) == 48 && le(h + 14, 2) == 256 && h[16] == 0 && h[17] == 1
	    && h[18] == 0x83 && h[19] == 5;
}
