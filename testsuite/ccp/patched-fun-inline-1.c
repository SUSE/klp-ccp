/*
 * The copy of a patched function getting external linkage must be
 * emitted out of line: 'inline', 'gnu_inline' and 'always_inline' get
 * removed from its definition and prototypes, including block scope
 * ones. 'inline' on patched functions with
 * internal linkage is retained.
 */
static inline int pe_f(int x)
{
	return x;
}

static inline int pe_g(int x);

static inline int pe_g(int x)
{
	return x;
}

static inline __attribute__((gnu_inline)) int pe_h(int x)
{
	return x;
}

static inline __attribute__((gnu_inline, noinline)) int pe_i(int x)
{
	return x;
}

inline static int pe_j(int x)
{
	return x;
}

static inline __attribute__((always_inline)) int pe_m(int x)
{
	return x;
}

static inline int ps_k(int x)
{
	return x;
}

int pu_l(int x)
{
	extern __inline__ int pe_g(int x);

	return pe_f(x) + pe_g(x) + pe_h(x) + pe_i(x) + pe_j(x) + pe_m(x) + ps_k(x);
}
