/*
 * The Linux kernel #defines 'inline' to imply gnu_inline. Removing
 * the 'inline' from a patched function made extern makes the macro
 * get rewritten.
 */
#define notrace __attribute__((no_instrument_function))
#define inline inline __attribute__((gnu_inline)) notrace

static inline int pe_f(int x);

static inline int pe_f(int x)
{
	return x;
}

static inline int ps_g(int x)
{
	return x;
}

int pu_h(int x)
{
	return pe_f(x) + ps_g(x);
}
