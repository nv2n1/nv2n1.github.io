---

title: "ck_pr_inc(3)"
name: "ck_pr_inc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_inc/"
description: "ck_pr_inc – atomic increment operations"
---

<p><code>ck_pr_inc_ptr</code>, <code>ck_pr_inc_ptr_zero</code>, <code>ck_pr_inc_ptr_is_zero</code>, <code>ck_pr_inc_double</code>, <code>ck_pr_inc_double_zero</code>, <code>ck_pr_inc_double_is_zero</code>, <code>ck_pr_inc_char</code>, <code>ck_pr_inc_char_zero</code>, <code>ck_pr_inc_char_is_zero</code>, <code>ck_pr_inc_uint</code>, <code>ck_pr_inc_uint_zero</code>, <code>ck_pr_inc_uint_is_zero</code>, <code>ck_pr_inc_int</code>, <code>ck_pr_inc_int_zero</code>, <code>ck_pr_inc_int_is_zero</code>, <code>ck_pr_inc_64</code>, <code>ck_pr_inc_64_zero</code>, <code>ck_pr_inc_64_is_zero</code>, <code>ck_pr_inc_32</code>, <code>ck_pr_inc_32_zero</code>, <code>ck_pr_inc_32_is_zero</code>, <code>ck_pr_inc_16</code>, <code>ck_pr_inc_16_zero</code>, <code>ck_pr_inc_16_is_zero</code>, <code>ck_pr_inc_8</code>, <code>ck_pr_inc_8_zero</code>, <code>ck_pr_inc_8_is_zero</code> – atomic increment operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void
ck_pr_inc_ptr(void *target);
void
ck_pr_inc_ptr_zero(void *target, bool *z);
bool
ck_pr_inc_ptr_is_zero(void *target);
void
ck_pr_inc_double(double *target);
void
ck_pr_inc_double_zero(double *target, bool *z);
bool
ck_pr_inc_double_is_zero(double *target);
void
ck_pr_inc_char(char *target);
void
ck_pr_inc_char_zero(char *target, bool *z);
bool
ck_pr_inc_char_is_zero(char *target);
void
ck_pr_inc_uint(unsigned int *target);
void
ck_pr_inc_uint_zero(unsigned int *target, bool *z);
bool
ck_pr_inc_uint_is_zero(unsigned int *target);
void
ck_pr_inc_int(int *target);
void
ck_pr_inc_int_zero(int *target, bool *z);
bool
ck_pr_inc_int_is_zero(int *target);
void
ck_pr_inc_64(uint64_t *target);
void
ck_pr_inc_64_zero(uint64_t *target, bool *z);
bool
ck_pr_inc_64_is_zero(uint64_t *target);
void
ck_pr_inc_32(uint32_t *target);
void
ck_pr_inc_32_zero(uint32_t *target, bool *z);
bool
ck_pr_inc_32_is_zero(uint32_t *target);
void
ck_pr_inc_16(uint16_t *target);
void
ck_pr_inc_16_zero(uint16_t *target, bool *z);
bool
ck_pr_inc_16_is_zero(uint16_t *target);
void
ck_pr_inc_8(uint8_t *target);
void
ck_pr_inc_8_zero(uint8_t *target, bool *z);
bool
ck_pr_inc_8_is_zero(uint8_t *target);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_inc</code>(<var>3</var>) family of functions atomically increment the value pointed to by <var>target</var>.</p> <h2>RETURN VALUES</h2>
<p>The ck_pr_inc_zero family of functions set the value pointed to by <var>z</var> to true if the result of the increment operation was 0. The functions set the value pointed to by <var>z</var> false otherwise. The ck_pr_inc_is_zero family of function return true if the result of the decrement operation was 0 and false otherwise.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
