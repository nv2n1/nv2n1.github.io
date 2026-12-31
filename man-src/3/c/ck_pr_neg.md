---

title: "ck_pr_neg(3)"
name: "ck_pr_neg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_neg/"
description: "ck_pr_neg – atomic negation operations"
---

<p><code>ck_pr_neg_ptr</code>, <code>ck_pr_neg_ptr_zero</code>, <code>ck_pr_neg_double</code>, <code>ck_pr_neg_double_zero</code>, <code>ck_pr_neg_char</code>, <code>ck_pr_neg_char_zero</code>, <code>ck_pr_neg_uint</code>, <code>ck_pr_neg_uint_zero</code>, <code>ck_pr_neg_int</code>, <code>ck_pr_neg_int_zero</code>, <code>ck_pr_neg_64</code>, <code>ck_pr_neg_64_zero</code>, <code>ck_pr_neg_32</code>, <code>ck_pr_neg_32_zero</code>, <code>ck_pr_neg_16</code>, <code>ck_pr_neg_16_zero</code>, <code>ck_pr_neg_8</code>, <code>ck_pr_neg_8_zero</code> – atomic negation operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void
ck_pr_neg_ptr(void *target);
void
ck_pr_neg_ptr_zero(void *target, bool *z);
void
ck_pr_neg_double(double *target);
void
ck_pr_neg_double_zero(double *target, bool *z);
void
ck_pr_neg_char(char *target);
void
ck_pr_neg_char_zero(char *target, bool *z);
void
ck_pr_neg_uint(unsigned int *target);
void
ck_pr_neg_uint_zero(unsigned int *target, bool *z);
void
ck_pr_neg_int(int *target);
void
ck_pr_neg_int_zero(int *target, bool *z);
void
ck_pr_neg_64(uint64_t *target);
void
ck_pr_neg_64_zero(uint64_t *target, bool *z);
void
ck_pr_neg_32(uint32_t *target);
void
ck_pr_neg_32_zero(uint32_t *target, bool *z);
void
ck_pr_neg_16(uint16_t *target);
void
ck_pr_neg_16_zero(uint16_t *target, bool *z);
void
ck_pr_neg_8(uint8_t *target);
void
ck_pr_neg_8_zero(uint8_t *target, bool *z);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_neg</code>(<var>3</var>) family of functions atomically negate the value pointed to by <var>target</var>.</p> <h2>RETURN VALUES</h2>
<p>The ck_pr_neg_zero functions set the value pointed to by <var>z</var> if the result of the negation operation was 0. They set the pointed to value to false otherwise.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
