---

title: "ck_rhs_stat(3)"
name: "ck_rhs_stat"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_stat/"
description: "ck_rhs_stat – get hash set status"
---

<p><code>ck_rhs_stat</code> – get hash set status</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
void
ck_rhs_stat(ck_rhs_t *hs, struct ck_rhs_stat *st);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_stat</code>(<var>3</var>) function will store various hash set statistics in the object pointed to by <var>st</var>. The ck_rhs_stat structure is defined as follows:</p> <pre>struct ck_rhs_stat {
	unsigned long n_entries;    /* Current number of keys in hash set. */
	unsigned int probe_maximum; /* Longest read-side probe sequence. */
};</pre> <h2>RETURN VALUES</h2>
<p><code>ck_rhs_stat</code>(<var>3</var>) has no return value.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>hs</var> is uninitialized. Behavior is undefined if this function is called by a non-writer thread.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
