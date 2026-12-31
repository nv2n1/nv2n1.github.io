---

title: "ck_rhs_get(3)"
name: "ck_rhs_get"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_get/"
description: "ck_rhs_get – load a key from a hash set"
---

<p><code>ck_rhs_get</code> – load a key from a hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
void *
ck_rhs_get(ck_rhs_t *hs, unsigned long hash, const void *key);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_get</code>(<var>3</var>) function will return a pointer to a key in the hash set <var>hs</var> that is of equivalent value to the object pointed to by <var>key</var>. The key specified by <var>key</var> is expected to have the hash value specified by the <var>hash</var> argument (which is to have been previously generated using the <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3) macro).</p> <h2>RETURN VALUES</h2>
<p>If the provided key is a member of <var>hs</var> then a pointer to the key as stored in <var>hs</var> is returned. If the key was not found in <var>hs</var> then a value of <code>NULL</code> is returned.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>entry</var> or <var>hs</var> are uninitialized.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
