---

title: "ck_rhs_next(3)"
name: "ck_rhs_next"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_next/"
description: "ck_rhs_next – iterate to next entry in hash set"
---

<p><code>ck_rhs_next</code> – iterate to next entry in hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
bool
ck_rhs_next(ck_rhs_t *hs, ck_rhs_iterator_t *iterator, void **entry);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_next</code>(<var>3</var>) function will increment the iterator object pointed to by <var>iterator</var> to point to the next non-empty hash set entry. If <code>ck_rhs_next</code>(<var>3</var>) returns true then the pointer pointed to by <var>entry</var> is initialized to the current hash set key pointed to by the <var>iterator</var> object.</p>
<p>It is expected that <var>iterator</var> has been initialized using the <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3) function or statically initialized using CK_RHS_ITERATOR_INITIALIZER.</p> <h2>RETURN VALUES</h2>
<p>If <code>ck_rhs_next</code>(<var>3</var>) returns true then the object pointed to by <var>entry</var> points to a valid hash set key. If <code>ck_rhs_next</code>(<var>3</var>) returns false then the value of the object pointed to by <var>entry</var> is undefined.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>iterator</var> or <var>hs</var> are uninitialized.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
