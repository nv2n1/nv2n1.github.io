---

title: "ck_pr_faa(3)"
name: "ck_pr_faa"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_faa/"
description: "ck_pr_faa_ptr, ck_pr_faa_double, ck_pr_faa_char, ck_pr_faa_uint, ck_pr_faa_int, ck_pr_faa_64, ck_pr_faa_32, ck_pr_faa_16, ck_pr_faa_8 – atomic fetch-and-add operations"
---

<p><code>ck_pr_faa_ptr</code>, <code>ck_pr_faa_double</code>, <code>ck_pr_faa_char</code>, <code>ck_pr_faa_uint</code>, <code>ck_pr_faa_int</code>, <code>ck_pr_faa_64</code>, <code>ck_pr_faa_32</code>, <code>ck_pr_faa_16</code>, <code>ck_pr_faa_8</code> – atomic fetch-and-add operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
uintptr_t
ck_pr_faa_ptr(void *target, uintptr_t delta);
double
ck_pr_faa_double(double *target, double delta);
char
ck_pr_faa_char(char *target, char delta);
unsigned int
ck_pr_faa_uint(unsigned int *target, unsigned int delta);
int
ck_pr_faa_int(int *target, int delta);
uint64_t
ck_pr_faa_64(uint64_t *target, uint64_t delta);
uint32_t
ck_pr_faa_32(uint32_t *target, uint32_t delta);
uint16_t
ck_pr_faa_16(uint16_t *target, uint16_t delta);
uint8_t
ck_pr_faa_8(uint8_t *target, uint8_t delta);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_faa</code>(<var>3</var>) family of functions atomically fetch the value pointed to by <var>target</var> and add the value specified by <var>delta</var> to the value pointed to by <var>target</var>.</p> <h2>RETURN VALUES</h2>
<p>This function returns the value pointed to by <var>target</var> at the time of operation invocation before the addition operation is applied.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
