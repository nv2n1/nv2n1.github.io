---

title: "ck_pr_cas(3)"
name: "ck_pr_cas"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_cas/"
description: "ck_pr_cas – atomic compare-and-swap operations"
---

<p><code>ck_pr_cas_ptr</code>, <code>ck_pr_cas_ptr_value</code>, <code>ck_pr_cas_ptr_2</code>, <code>ck_pr_cas_ptr_2_value</code>, <code>ck_pr_cas_double</code>, <code>ck_pr_cas_double_value</code>, <code>ck_pr_cas_char</code>, <code>ck_pr_cas_char_value</code>, <code>ck_pr_cas_uint</code>, <code>ck_pr_cas_uint_value</code>, <code>ck_pr_cas_int</code>, <code>ck_pr_cas_int_value</code>, <code>ck_pr_cas_64_2</code>, <code>ck_pr_cas_64_2_value</code>, <code>ck_pr_cas_64</code>, <code>ck_pr_cas_64_value</code>, <code>ck_pr_cas_32</code>, <code>ck_pr_cas_32_value</code>, <code>ck_pr_cas_16</code>, <code>ck_pr_cas_16_value</code>, <code>ck_pr_cas_8</code>, <code>ck_pr_cas_8_value</code> – atomic compare-and-swap operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
bool
ck_pr_cas_ptr(void *target, void *old_value, void *new_value);
bool
ck_pr_cas_ptr_value(void *target, void *old_value, void *new_value, void *original_value);
bool
ck_pr_cas_ptr_2(void *target, void *old_value, void *new_value);
bool
ck_pr_cas_ptr_2_value(void *target, void *old_value, void *new_value, void *original_value);
bool
ck_pr_cas_double(double *target, double old_value, double new_value);
bool
ck_pr_cas_double_value(double *target, double old_value, double new_value, double *original_value);
bool
ck_pr_cas_char(char *target, char old_value, char new_value);
bool
ck_pr_cas_char_value(char *target, char old_value, char new_value, char *original_value);
bool
ck_pr_cas_uint(unsigned int *target, unsigned int old_value, unsigned int new_value);
bool
ck_pr_cas_uint_value(unsigned int *target, unsigned int old_value, unsigned int new_value, unsigned int *original_value);
bool
ck_pr_cas_int(int *target, int old_value, int new_value);
bool
ck_pr_cas_int_value(int *target, int old_value, int new_value, int *original_value);
bool
ck_pr_cas_64_2(uint64_t target[static 2], uint64_t old_value[static 2], uint64_t new_value[static 2]);
bool
ck_pr_cas_64_2_value(uint64_t target[static 2], uint64_t old_value[static 2], uint64_t new_value[static 2], uint64_t original_value[static 2]);
bool
ck_pr_cas_64(uint64_t *target, uint64_t old_value, uint64_t new_value);
bool
ck_pr_cas_64_value(uint64_t *target, uint64_t old_value, uint64_t new_value, uint64_t *original_value);
bool
ck_pr_cas_32(uint32_t *target, uint32_t old_value, uint32_t new_value);
bool
ck_pr_cas_32_value(uint32_t *target, uint32_t old_value, uint32_t new_value, uint32_t *original_value);
bool
ck_pr_cas_16(uint16_t *target, uint16_t old_value, uint16_t new_value);
bool
ck_pr_cas_16_value(uint16_t *target, uint16_t old_value, uint16_t new_value, uint16_t *original_value);
bool
ck_pr_cas_8(uint8_t *target, uint8_t old_value, uint8_t new_value);
bool
ck_pr_cas_8_value(uint8_t *target, uint8_t old_value, uint8_t new_value, uint8_t *original_value);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_cas</code>(<var>3</var>) family of functions atomically compare the value in <var>target</var> for equality with <var>old_value</var> and if so, replace the value pointed to by <var>target</var> with the value specified by <var>new_value</var>. If the value in <var>target</var> was not equal to the value specified by <var>old_value</var> then no modifications occur to the value in <var>target</var>. The *_value form of these functions unconditionally update <var>original_value</var>.</p> <h2>RETURN VALUES</h2>
<p>This family of functions return true if the value in <var>target</var> was modified as a result of the operation. Otherwise, they return false.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
