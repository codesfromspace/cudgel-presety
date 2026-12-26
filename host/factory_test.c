/* Host test: all 16 factory projects, every pattern of each: valid, heard,
 * not over the top. With a directory, also a WAV of each project. */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include "../engine/vs_engine.h"
static int32_t b[256];
static void hdr(FILE *f, unsigned n)
{
    unsigned v; unsigned short s;
#define W4(x) v = (x); fwrite(&v, 4, 1, f)
#define W2(x) s = (x); fwrite(&s, 2, 1, f)
    fwrite("RIFF", 1, 4, f); W4(36 + n * 4); fwrite("WAVEfmt ", 1, 8, f); W4(16); W2(1); W2(2); W4(VS_SR); W4(VS_SR * 4); W2(4); W2(16);
    fwrite("data", 1, 4, f); W4(n * 4);
}
int main(int argc, char **argv)
{
    int bad = 0; static struct vs_state again;
    vs_engine_init();
    struct vs_state *s = vs_state();
    for (unsigned p = 0; p < VS_SLOTS; ++p) {
        vs_transport(0); vs_engine_factory(p); vs_engine_apply_all();
        if (!vs_state_valid(s)) { printf("FAIL: project %u is not valid\n", p + 1); return 1; }
        again = *s; vs_engine_factory(p);
        if (memcmp(&again, s, sizeof again)) { printf("FAIL: project %u differs the second time\n", p + 1); ++bad; }
        for (unsigned a = 0; a < 16; ++a) for (unsigned c = a + 1; c < 16; ++c)
            if (!memcmp(&s->pattern[a], &s->pattern[c], sizeof s->pattern[a]) && !memcmp(&s->kit[a], &s->kit[c], sizeof s->kit[a])) { printf("FAIL: %u: patterns %u and %u are the same\n", p + 1, a + 1, c + 1); ++bad; }
        const unsigned n = (unsigned)(60.0 / s->mparam[VS_M_TEMPO] * 8 * VS_SR / 128) + 1;    /* two bars */
        FILE *f = 0; char path[256];
        if (argc > 1) { snprintf(path, sizeof path, "%s/%02u.wav", argv[1], p + 1); f = fopen(path, "wb"); hdr(f, n * 16 * 128); }
        printf("%2u %.12s", p + 1, s->name);
        uint32_t now = 1000 + p * 1000000u;
        for (unsigned q = 0; q < 16; ++q) {
            vs_pattern_select(q); vs_lfo_tick(now);
            if (!q) { vs_locks_prepare(); vs_transport(1); }
            double sum = 0, pk = 0; long clip = 0;
            for (unsigned k = 0; k < n; ++k) {
                now += 3; vs_lfo_tick(now); vs_locks_prepare(); vs_render(b, 128);
                for (int i = 0; i < 256; ++i) { double x = b[i] / 8388608.0; short y = (short)(x * 32767); sum += x * x; if (fabs(x) > pk) pk = fabs(x); clip += fabs(x) > .999; if (f) fwrite(&y, 2, 1, f); }
            }
            double r = sqrt(sum / (n * 256.0)); printf(" %3.0f", 1000 * r);
            if (r < .02 || r > .5 || clip > 200) { printf("!%ld", clip); ++bad; }
        }
        puts(""); if (f) fclose(f);
    }
    if (bad) { printf("%d failed\n", bad); return 1; }
    puts("factory projects: 256 patterns, all checks passed"); return 0;
}
