---

title: "ck_rhs_fas(3)"
name: "ck_rhs_fas"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_fas/"
description: "ck_rhs_fas – fetch and store key in hash set"
---

<p><code>ck_rhs_fas</code> – fetch and store key in hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
bool
ck_rhs_fas(ck_rhs_t *hs, unsigned long hash, const void *key, void **previous);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_fas</code>(<var>3</var>) function will fetch and store the key specified by the <var>key</var> argument in the hash set pointed to by the <var>hs</var> argument. The key specified by <var>key</var> is expected to have the hash value specified by the <var>hash</var> argument (which was previously generated using the <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3) macro).</p>
<p>If the call to <code>ck_rhs_fas</code>(<var>3</var>) was successful then the key specified by <var>key</var> was successfully stored in the hash set pointed to by <var>hs</var>. The key must already exist in the hash set, and is replaced by <var>key</var> and the previous value is stored into the void pointer pointed to by the <var>previous</var> argument. If the key does not exist in the hash set then the function will return false and the hash set is unchanged. This function is guaranteed to be stable with respect to memory usage.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ck_rhs_fas</code>(<var>3</var>) returns true and otherwise returns false on failure.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>key</var> or <var>hs</var> are uninitialized.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
