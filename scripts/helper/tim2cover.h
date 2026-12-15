/*
 * Builds the TIM2 file of a cover of the Game Collection archive: an RGBA image reduced to an 8-bit
 * picture with a palette of 256 colors.
 */

#ifndef TIM2COVER_H
#define TIM2COVER_H

#ifdef __cplusplus
extern "C" {
#endif

int Tim2CoverEncode(const unsigned char *rgba, int width, int height, const unsigned char *ctime, unsigned char **file,
    int *size);
int Tim2CoverCheck(const unsigned char *file, unsigned int size);

#ifdef __cplusplus
}
#endif

#endif
