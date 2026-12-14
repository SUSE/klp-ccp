/*
 * The Linux kernel's __always_inline: with the 'inline' gone from a
 * patched function made extern, always_inline must go as well.
 */
#define notrace __attribute__((no_instrument_function))
#define inline inline __attribute__((gnu_inline)) notrace
#define __always_inline inline __attribute__((__always_inline__))

static __always_inline int pe_f(int x)
{
	return x;
}
