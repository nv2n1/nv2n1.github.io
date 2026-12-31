---

title: "ck_hs_iterator_init(3)"
name: "ck_hs_iterator_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_hs_iterator_init/"
description: "ck_hs_iterator_init – initialize hash set iterator"
---

<p><code>ck_hs_iterator_init</code> – initialize hash set iterator</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_hs.h&gt;</code></pre><p>ck_hs_iterator_t iterator = CK_HS_ITERATOR_INITIALIZER</p><pre><code>void
ck_hs_iterator_init(ck_hs_iterator_t *iterator);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_hs_iterator_init</code>(<var>3</var>) function will initialize the object pointed to by the <var>iterator</var> argument. Alternatively, an iterator may be statically initialized by assigning it to the CK_HS_ITERATOR_INITIALIZER value.</p>
<p>An iterator is used to iterate through hash set entries with the <a href="/docs/linux/man/3-ck_hs_next/">ck_hs_next</a>(3) function.</p> <h2>RETURN VALUES</h2>
<p><code>ck_hs_iterator_init</code>(<var>3</var>) has no return value.</p> <h2>ERRORS</h2>
<p>This function will not fail.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_hs_init/">ck_hs_init</a>(3), <a href="/docs/linux/man/3-ck_hs_move/">ck_hs_move</a>(3), <a href="/docs/linux/man/3-ck_hs_destroy/">ck_hs_destroy</a>(3), <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3), <a href="/docs/linux/man/3-ck_hs_next/">ck_hs_next</a>(3), <a href="/docs/linux/man/3-ck_hs_get/">ck_hs_get</a>(3), <a href="/docs/linux/man/3-ck_hs_put/">ck_hs_put</a>(3), <a href="/docs/linux/man/3-ck_hs_put_unique/">ck_hs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_hs_set/">ck_hs_set</a>(3), <a href="/docs/linux/man/3-ck_hs_fas/">ck_hs_fas</a>(3), <a href="/docs/linux/man/3-ck_hs_remove/">ck_hs_remove</a>(3), <a href="/docs/linux/man/3-ck_hs_grow/">ck_hs_grow</a>(3), <a href="/docs/linux/man/3-ck_hs_rebuild/">ck_hs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_hs_gc/">ck_hs_gc</a>(3), <a href="/docs/linux/man/3-ck_hs_count/">ck_hs_count</a>(3), <a href="/docs/linux/man/3-ck_hs_reset/">ck_hs_reset</a>(3), <a href="/docs/linux/man/3-ck_hs_reset_size/">ck_hs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_hs_stat/">ck_hs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
