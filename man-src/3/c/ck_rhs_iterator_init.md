---

title: "ck_rhs_iterator_init(3)"
name: "ck_rhs_iterator_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_iterator_init/"
description: "ck_rhs_iterator_init – initialize hash set iterator"
---

<p><code>ck_rhs_iterator_init</code> – initialize hash set iterator</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;</code></pre><p>ck_rhs_iterator_t iterator = CK_RHS_ITERATOR_INITIALIZER</p><pre><code>void
ck_rhs_iterator_init(ck_rhs_iterator_t *iterator);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_iterator_init</code>(<var>3</var>) function will initialize the object pointed to by the <var>iterator</var> argument. Alternatively, an iterator may be statically initialized by assigning it to the CK_RHS_ITERATOR_INITIALIZER value.</p>
<p>An iterator is used to iterate through hash set entries with the <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3) function.</p> <h2>RETURN VALUES</h2>
<p><code>ck_rhs_iterator_init</code>(<var>3</var>) has no return value.</p> <h2>ERRORS</h2>
<p>This function will not fail.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
