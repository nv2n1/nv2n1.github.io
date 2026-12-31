---

title: "ck_pr_add(3)"
name: "ck_pr_add"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_add/"
description: "ck_pr_add_ptr, ck_pr_add_double, ck_pr_add_char, ck_pr_add_uint, ck_pr_add_int, ck_pr_add_64, ck_pr_add_32, ck_pr_add_16, ck_pr_add_8 – atomic addition operations"
---

<p><code>ck_pr_add_ptr</code>, <code>ck_pr_add_double</code>, <code>ck_pr_add_char</code>, <code>ck_pr_add_uint</code>, <code>ck_pr_add_int</code>, <code>ck_pr_add_64</code>, <code>ck_pr_add_32</code>, <code>ck_pr_add_16</code>, <code>ck_pr_add_8</code> – atomic addition operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void
ck_pr_add_ptr(void *target, uintptr_t delta);
void
ck_pr_add_double(double *target, double delta);
void
ck_pr_add_char(char *target, char delta);
void
ck_pr_add_uint(unsigned int *target, unsigned int delta);
void
ck_pr_add_int(int *target, int delta);
void
ck_pr_add_64(uint64_t *target, uint64_t delta);
void
ck_pr_add_32(uint32_t *target, uint32_t delta);
void
ck_pr_add_16(uint16_t *target, uint16_t delta);
void
ck_pr_add_8(uint8_t *target, uint8_t delta);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_add</code>(<var>3</var>) family of functions atomically add the value specified by <var>delta</var> to the value pointed to by <var>target</var>.</p> <h2>RETURN VALUES</h2>
<p>This family of functions does not have a return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
