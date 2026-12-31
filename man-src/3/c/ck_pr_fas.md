---

title: "ck_pr_fas(3)"
name: "ck_pr_fas"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_fas/"
description: "ck_pr_fas_ptr, ck_pr_fas_double, ck_pr_fas_char, ck_pr_fas_uint, ck_pr_fas_int, ck_pr_fas_64, ck_pr_fas_32, ck_pr_fas_16, ck_pr_fas_8 – atomic swap operations"
---

<p><code>ck_pr_fas_ptr</code>, <code>ck_pr_fas_double</code>, <code>ck_pr_fas_char</code>, <code>ck_pr_fas_uint</code>, <code>ck_pr_fas_int</code>, <code>ck_pr_fas_64</code>, <code>ck_pr_fas_32</code>, <code>ck_pr_fas_16</code>, <code>ck_pr_fas_8</code> – atomic swap operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void *
ck_pr_fas_ptr(void *target, void *new_value);
double
ck_pr_fas_double(double *target, double new_value);
char
ck_pr_fas_char(char *target, char new_value);
unsigned int
ck_pr_fas_uint(unsigned int *target, unsigned int new_value);
int
ck_pr_fas_int(int *target, int new_value);
uint64_t
ck_pr_fas_64(uint64_t *target, uint64_t new_value);
uint32_t
ck_pr_fas_32(uint32_t *target, uint32_t new_value);
uint16_t
ck_pr_fas_16(uint16_t *target, uint16_t new_value);
uint8_t
ck_pr_fas_8(uint8_t *target, uint8_t new_value);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_fas</code>(<var>3</var>) family of functions atomically fetch the value pointed to by <var>target</var> and replace the value pointed to by <var>target</var> with the value specified by <var>new_value</var>.</p> <h2>RETURN VALUES</h2>
<p>This function returns the value pointed to by <var>target</var> at the time of operation invocation before it was atomically replaced with <var>new_value</var>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
