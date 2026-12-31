---

title: "ck_hs_get(3)"
name: "ck_hs_get"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_hs_get/"
description: "ck_hs_get – load a key from a hash set"
---

<p><code>ck_hs_get</code> – load a key from a hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_hs.h&gt;
void *
ck_hs_get(ck_hs_t *hs, unsigned long hash, const void *key);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_hs_get</code>(<var>3</var>) function will return a pointer to a key in the hash set <var>hs</var> that is of equivalent value to the object pointed to by <var>key</var>. The key specified by <var>key</var> is expected to have the hash value specified by the <var>hash</var> argument (which is to have been previously generated using the <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3) macro).</p> <h2>RETURN VALUES</h2>
<p>If the provided key is a member of <var>hs</var> then a pointer to the key as stored in <var>hs</var> is returned. If the key was not found in <var>hs</var> then a value of <code>NULL</code> is returned.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>entry</var> or <var>hs</var> are uninitialized.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_hs_init/">ck_hs_init</a>(3), <a href="/docs/linux/man/3-ck_hs_move/">ck_hs_move</a>(3), <a href="/docs/linux/man/3-ck_hs_destroy/">ck_hs_destroy</a>(3), <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3), <a href="/docs/linux/man/3-ck_hs_iterator_init/">ck_hs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_hs_next/">ck_hs_next</a>(3), <a href="/docs/linux/man/3-ck_hs_put/">ck_hs_put</a>(3), <a href="/docs/linux/man/3-ck_hs_put_unique/">ck_hs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_hs_set/">ck_hs_set</a>(3), <a href="/docs/linux/man/3-ck_hs_fas/">ck_hs_fas</a>(3), <a href="/docs/linux/man/3-ck_hs_remove/">ck_hs_remove</a>(3), <a href="/docs/linux/man/3-ck_hs_grow/">ck_hs_grow</a>(3), <a href="/docs/linux/man/3-ck_hs_rebuild/">ck_hs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_hs_gc/">ck_hs_gc</a>(3), <a href="/docs/linux/man/3-ck_hs_count/">ck_hs_count</a>(3), <a href="/docs/linux/man/3-ck_hs_reset/">ck_hs_reset</a>(3), <a href="/docs/linux/man/3-ck_hs_reset_size/">ck_hs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_hs_stat/">ck_hs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
