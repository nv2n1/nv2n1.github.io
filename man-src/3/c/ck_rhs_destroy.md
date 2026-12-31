---

title: "ck_rhs_destroy(3)"
name: "ck_rhs_destroy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_destroy/"
description: "ck_rhs_destroy – destroy hash set"
---

<p><code>ck_rhs_destroy</code> – destroy hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
void
ck_rhs_destroy(ck_rhs_t *hs);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_destroy</code>(<var>3</var>) function will request that the underlying allocator, as specified by the <a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3) function, immediately destroy the object pointed to by the <var>hs</var> argument. The user must guarantee that no threads are accessing the object pointed to by <var>hs</var> when <code>ck_rhs_destroy</code>(<var>3</var>) is called.</p> <h2>RETURN VALUES</h2>
<p><code>ck_rhs_destroy</code>(<var>3</var>) has no return value.</p> <h2>ERRORS</h2>
<p>This function is guaranteed not to fail.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
