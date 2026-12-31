---

title: "ck_hs_put_unique(3)"
name: "ck_hs_put_unique"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_hs_put_unique/"
description: "ck_hs_put_unique – unconditionally store unique key into a hash set"
---

<p><code>ck_hs_put_unique</code> – unconditionally store unique key into a hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_hs.h&gt;
bool
ck_hs_put_unique(ck_hs_t *hs, unsigned long hash, const void *key);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_hs_put_unique</code>(<var>3</var>) function will store the key specified by the <var>key</var> argument in the hash set pointed to by the <var>hs</var> argument. The key specified by <var>key</var> is expected to have the hash value specified by the <var>hash</var> argument (which was previously generated using the <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3) macro).</p>
<p>If the call to <code>ck_hs_put</code>(<var>3</var>) was successful then the key specified by <var>key</var> was successfully stored in the hash set pointed to by <var>hs</var>. The function will cause undefined behavior if a key with an equivalent value is already present in the hash set. For replacement semantics, please see the <a href="/docs/linux/man/3-ck_hs_set/">ck_hs_set</a>(3) function.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ck_hs_put_unique</code>(<var>3</var>) returns true and otherwise returns false on failure.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>key</var> or <var>hs</var> are uninitialized. The function will also return false if the hash set could not be enlarged to accomodate key insertion. The function will result in undefined behavior if called for an already inserted key value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_hs_init/">ck_hs_init</a>(3), <a href="/docs/linux/man/3-ck_hs_move/">ck_hs_move</a>(3), <a href="/docs/linux/man/3-ck_hs_destroy/">ck_hs_destroy</a>(3), <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3), <a href="/docs/linux/man/3-ck_hs_iterator_init/">ck_hs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_hs_next/">ck_hs_next</a>(3), <a href="/docs/linux/man/3-ck_hs_get/">ck_hs_get</a>(3), <a href="/docs/linux/man/3-ck_hs_put/">ck_hs_put</a>(3), <a href="/docs/linux/man/3-ck_hs_set/">ck_hs_set</a>(3), <a href="/docs/linux/man/3-ck_hs_fas/">ck_hs_fas</a>(3), <a href="/docs/linux/man/3-ck_hs_remove/">ck_hs_remove</a>(3), <a href="/docs/linux/man/3-ck_hs_grow/">ck_hs_grow</a>(3), <a href="/docs/linux/man/3-ck_hs_rebuild/">ck_hs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_hs_gc/">ck_hs_gc</a>(3), <a href="/docs/linux/man/3-ck_hs_count/">ck_hs_count</a>(3), <a href="/docs/linux/man/3-ck_hs_reset/">ck_hs_reset</a>(3), <a href="/docs/linux/man/3-ck_hs_reset_size/">ck_hs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_hs_stat/">ck_hs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
