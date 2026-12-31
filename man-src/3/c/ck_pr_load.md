---

title: "ck_pr_load(3)"
name: "ck_pr_load"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_load/"
description: "ck_pr_load_ptr, ck_pr_load_double, ck_pr_load_uint, ck_pr_load_int, ck_pr_load_char, ck_pr_load_64, ck_pr_load_32, ck_pr_load_16, ck_pr_load_8 – atomic volatile load operations"
---

<p><code>ck_pr_load_ptr</code>, <code>ck_pr_load_double</code>, <code>ck_pr_load_uint</code>, <code>ck_pr_load_int</code>, <code>ck_pr_load_char</code>, <code>ck_pr_load_64</code>, <code>ck_pr_load_32</code>, <code>ck_pr_load_16</code>, <code>ck_pr_load_8</code> – atomic volatile load operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void *
ck_pr_load_ptr(const void *target);
double
ck_pr_load_double(const double *target);
unsigned int
ck_pr_load_uint(const unsigned int *target);
int
ck_pr_load_int(const int *target);
char
ck_pr_load_char(const char *target);
uint64_t
ck_pr_load_64(const uint64_t *target);
uint32_t
ck_pr_load_32(const uint32_t *target);
uint16_t
ck_pr_load_16(const uint16_t *target);
uint8_t
ck_pr_load_8(const uint8_t *target);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_load</code>(<var>3</var>) family of functions atomically loads the value pointed to by <var>target</var> and returns it. This family of functions always serves as an implicit compiler barrier and is not susceptible to re-ordering by the compiler.</p> <h2>RETURN VALUES</h2>
<p>This family of functions returns the value contained in the location pointed to by the first argument.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_store/">ck_pr_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
