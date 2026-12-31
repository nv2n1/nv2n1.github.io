---

title: "ck_pr_not(3)"
name: "ck_pr_not"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_not/"
description: "ck_pr_not_ptr, ck_pr_not_double, ck_pr_not_char, ck_pr_not_uint, ck_pr_not_int, ck_pr_not_64, ck_pr_not_32, ck_pr_not_16, ck_pr_not_8 – atomic complement operations"
---

<p><code>ck_pr_not_ptr</code>, <code>ck_pr_not_double</code>, <code>ck_pr_not_char</code>, <code>ck_pr_not_uint</code>, <code>ck_pr_not_int</code>, <code>ck_pr_not_64</code>, <code>ck_pr_not_32</code>, <code>ck_pr_not_16</code>, <code>ck_pr_not_8</code> – atomic complement operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void
ck_pr_not_ptr(void *target);
void
ck_pr_not_double(double *target);
void
ck_pr_not_char(char *target);
void
ck_pr_not_uint(unsigned int *target);
void
ck_pr_not_int(int *target);
void
ck_pr_not_64(uint64_t *target);
void
ck_pr_not_32(uint32_t *target);
void
ck_pr_not_16(uint16_t *target);
void
ck_pr_not_8(uint8_t *target);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_not</code>(<var>3</var>) family of functions atomically complement the value pointed to by <var>target</var>.</p> <h2>RETURN VALUES</h2>
<p>These functions have no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
