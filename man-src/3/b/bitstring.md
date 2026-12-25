---

title: "bitstring(3)"
name: "bitstring"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bitstring/"
description: "bit_alloc, bit_clear, bit_decl, bit_ffs, bit_nclear, bit_nset, bit_set, bitstr_size, bit_test – bit-string manipulation macros"
---

<p><code>bit_alloc</code>, <code>bit_clear</code>, <code>bit_decl</code>, <code>bit_ffs</code>, <code>bit_nclear</code>, <code>bit_nset</code>, <code>bit_set</code>, <code>bitstr_size</code>, <code>bit_test</code> – bit-string manipulation macros</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;bitstring.h&gt; (See
    libbsd(7) for include usage.)
  
  bitstr_t *
  
  bit_alloc(int
    nbits);
void
  
  bit_decl(bitstr_t
    *name, int
  nbits);
void
  
  bit_clear(bitstr_t
    *name, int
  bit);
void
  
  bit_ffc(bitstr_t
    *name, int nbits,
    int *value);
void
  
  bit_ffs(bitstr_t
    *name, int nbits,
    int *value);
void
  
  bit_nclear(bitstr_t
    *name, int start,
    int stop);
void
  
  bit_nset(bitstr_t
    *name, int start,
    int stop);
void
  
  bit_set(bitstr_t
    *name, int
  bit);
int
  
  bitstr_size(int
    nbits);
int
  
  bit_test(bitstr_t
    *name, int
  bit);</code></pre><h2>DESCRIPTION</h2>
<p>These macros operate on strings of bits.</p>
<p>The macro <code>bit_alloc</code>() returns a pointer of type “<var>bitstr_t *</var>” to sufficient space to store <var>nbits</var> bits, or <code>NULL</code> if no space is available.</p>
<p>The macro <code>bit_decl</code>() allocates sufficient space to store <var>nbits</var> bits on the stack.</p>
<p>The macro <code>bitstr_size</code>() returns the number of elements of type <var>bitstr_t</var> necessary to store <var>nbits</var> bits. This is useful for copying bit strings.</p>
<p>The macros <code>bit_clear</code>() and <code>bit_set</code>() clear or set the zero-based numbered bit <var>bit</var>, in the bit string <var>name</var>.</p>
<p>The <code>bit_nset</code>() and <code>bit_nclear</code>() macros set or clear the zero-based numbered bits from <var>start</var> through <var>stop</var> in the bit string <var>name</var>.</p>
<p>The <code>bit_test</code>() macro evaluates to non-zero if the zero-based numbered bit <var>bit</var> of bit string <var>name</var> is set, and zero otherwise.</p>
<p>The <code>bit_ffs</code>() macro stores in the location referenced by <var>value</var> the zero-based number of the first bit set in the array of <var>nbits</var> bits referenced by <var>name</var>. If no bits are set, the location referenced by <var>value</var> is set to -1.</p>
<p>The macro <code>bit_ffc</code>() stores in the location referenced by <var>value</var> the zero-based number of the first bit not set in the array of <var>nbits</var> bits referenced by <var>name</var>. If all bits are set, the location referenced by <var>value</var> is set to -1.</p>
<p>The arguments to these macros are evaluated only once and may safely have side effects.</p> <h2>EXAMPLES</h2> <pre>#include &lt;limits.h&gt;
#include &lt;bsd/bitstring.h&gt;

...
#define	LPR_BUSY_BIT		0
#define	LPR_FORMAT_BIT		1
#define	LPR_DOWNLOAD_BIT	2
...
#define	LPR_AVAILABLE_BIT	9
#define	LPR_MAX_BITS		10

make_lpr_available()
{
	bitstr_t bit_decl(bitlist, LPR_MAX_BITS);
	...
	bit_nclear(bitlist, 0, LPR_MAX_BITS - 1);
	...
	if (!bit_test(bitlist, LPR_BUSY_BIT)) {
		bit_clear(bitlist, LPR_FORMAT_BIT);
		bit_clear(bitlist, LPR_DOWNLOAD_BIT);
		bit_set(bitlist, LPR_AVAILABLE_BIT);
	}
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-malloc/">malloc</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>bitstring</code> functions first appeared in 4.4BSD.</p>
