---

title: "ck_pr_store(3)"
name: "ck_pr_store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pr_store/"
description: "ck_pr_store_ptr, ck_pr_store_double, ck_pr_store_uint, ck_pr_store_int, ck_pr_store_char, ck_pr_store_64, ck_pr_store_32, ck_pr_store_16, ck_pr_store_8 – atomic volatile store operations"
---

<p><code>ck_pr_store_ptr</code>, <code>ck_pr_store_double</code>, <code>ck_pr_store_uint</code>, <code>ck_pr_store_int</code>, <code>ck_pr_store_char</code>, <code>ck_pr_store_64</code>, <code>ck_pr_store_32</code>, <code>ck_pr_store_16</code>, <code>ck_pr_store_8</code> – atomic volatile store operations</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pr.h&gt;
void
ck_pr_store_ptr(void *target, void *value);
void
ck_pr_store_double(double *target, double value);
void
ck_pr_store_uint(unsigned int *target, unsigned int value);
void
ck_pr_store_int(int *target, int value);
void
ck_pr_store_char(char *target, char value);
void
ck_pr_store_64(uint64_t *target, uint64_t value);
void
ck_pr_store_32(uint32_t *target, uint32_t value);
void
ck_pr_store_16(uint16_t *target, uint16_t value);
void
ck_pr_store_8(uint8_t *target, uint8_t value);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_pr_store</code>(<var>3</var>) family of functions atomically stores the value specified by <var>value</var> into the location pointed to by <var>target</var>. This family of functions always serves as an implicit compiler barrier and is not susceptible to compiler re-ordering.</p> <h2>RETURN VALUES</h2>
<p>This family of functions has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_pr_fence_load/">ck_pr_fence_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_load_depends/">ck_pr_fence_load_depends</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_store/">ck_pr_fence_store</a>(3), <a href="/docs/linux/man/3-ck_pr_fence_memory/">ck_pr_fence_memory</a>(3), <a href="/docs/linux/man/3-ck_pr_add/">ck_pr_add</a>(3), <a href="/docs/linux/man/3-ck_pr_load/">ck_pr_load</a>(3), <a href="/docs/linux/man/3-ck_pr_fas/">ck_pr_fas</a>(3), <a href="/docs/linux/man/3-ck_pr_faa/">ck_pr_faa</a>(3), <a href="/docs/linux/man/3-ck_pr_inc/">ck_pr_inc</a>(3), <a href="/docs/linux/man/3-ck_pr_dec/">ck_pr_dec</a>(3), <a href="/docs/linux/man/3-ck_pr_neg/">ck_pr_neg</a>(3), <a href="/docs/linux/man/3-ck_pr_not/">ck_pr_not</a>(3), <a href="/docs/linux/man/3-ck_pr_sub/">ck_pr_sub</a>(3), <a href="/docs/linux/man/3-ck_pr_and/">ck_pr_and</a>(3), <a href="/docs/linux/man/3-ck_pr_or/">ck_pr_or</a>(3), <a href="/docs/linux/man/3-ck_pr_xor/">ck_pr_xor</a>(3), <a href="/docs/linux/man/3-ck_pr_cas/">ck_pr_cas</a>(3), <a href="/docs/linux/man/3-ck_pr_btc/">ck_pr_btc</a>(3), <a href="/docs/linux/man/3-ck_pr_bts/">ck_pr_bts</a>(3), <a href="/docs/linux/man/3-ck_pr_btr/">ck_pr_btr</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
