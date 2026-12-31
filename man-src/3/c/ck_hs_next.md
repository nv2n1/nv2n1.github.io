---

title: "ck_hs_next(3)"
name: "ck_hs_next"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_hs_next/"
description: "ck_hs_next – iterate to next entry in hash set"
---

<p><code>ck_hs_next</code> – iterate to next entry in hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_hs.h&gt;
bool
ck_hs_next(ck_hs_t *hs, ck_hs_iterator_t *iterator, void **entry);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_hs_next</code>(<var>3</var>) function will increment the iterator object pointed to by <var>iterator</var> to point to the next non-empty hash set entry. If <code>ck_hs_next</code>(<var>3</var>) returns true then the pointer pointed to by <var>entry</var> is initialized to the current hash set key pointed to by the <var>iterator</var> object.</p>
<p>It is expected that <var>iterator</var> has been initialized using the <a href="/docs/linux/man/3-ck_hs_iterator_init/">ck_hs_iterator_init</a>(3) function or statically initialized using CK_HS_ITERATOR_INITIALIZER.</p> <h2>RETURN VALUES</h2>
<p>If <code>ck_hs_next</code>(<var>3</var>) returns true then the object pointed to by <var>entry</var> points to a valid hash set key. If <code>ck_hs_next</code>(<var>3</var>) returns false then the value of the object pointed to by <var>entry</var> is undefined.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>iterator</var> or <var>hs</var> are uninitialized.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_hs_init/">ck_hs_init</a>(3), <a href="/docs/linux/man/3-ck_hs_move/">ck_hs_move</a>(3), <a href="/docs/linux/man/3-ck_hs_destroy/">ck_hs_destroy</a>(3), <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3), <a href="/docs/linux/man/3-ck_hs_iterator_init/">ck_hs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_hs_get/">ck_hs_get</a>(3), <a href="/docs/linux/man/3-ck_hs_put/">ck_hs_put</a>(3), <a href="/docs/linux/man/3-ck_hs_put_unique/">ck_hs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_hs_set/">ck_hs_set</a>(3), <a href="/docs/linux/man/3-ck_hs_fas/">ck_hs_fas</a>(3), <a href="/docs/linux/man/3-ck_hs_remove/">ck_hs_remove</a>(3), <a href="/docs/linux/man/3-ck_hs_grow/">ck_hs_grow</a>(3), <a href="/docs/linux/man/3-ck_hs_rebuild/">ck_hs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_hs_gc/">ck_hs_gc</a>(3), <a href="/docs/linux/man/3-ck_hs_count/">ck_hs_count</a>(3), <a href="/docs/linux/man/3-ck_hs_reset/">ck_hs_reset</a>(3), <a href="/docs/linux/man/3-ck_hs_reset_size/">ck_hs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_hs_stat/">ck_hs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
