---

title: "ck_hs_move(3)"
name: "ck_hs_move"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_hs_move/"
description: "ck_hs_move – move one from hash set to another"
---

<p><code>ck_hs_move</code> – move one from hash set to another</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_hs.h&gt;
bool
ck_hs_move(ck_hs_t *destination, ck_hs_t *source, ck_hs_hash_cb_t *hash_cb, ck_hs_compare_cb_t *compare_cb, struct ck_malloc *m);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_hs_move</code>(<var>3</var>) function will initialize <var>source</var> from <var>destination</var>. The hash function is set to <var>hash_cb</var>, comparison function to <var>compare_cb</var> and the allocator callbacks to <var>m</var>. Further modifications to <var>source</var> will result in undefined behavior. Concurrent <a href="/docs/linux/man/3-ck_hs_get/">ck_hs_get</a>(3) and <a href="/docs/linux/man/3-ck_hs_fas/">ck_hs_fas</a>(3) operations to <var>source</var> are legal until the next write operation to <var>destination</var>.</p>
<p>This operation moves ownership from one hash set object to another and re-assigns callback functions to developer-specified values. This allows for dynamic configuration of allocation callbacks and is necessary for use-cases involving executable code which may be unmapped underneath the hash set.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion <code>ck_hs_move</code>(<var>3</var>) returns true and otherwise returns false to indicate an error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_hs_init/">ck_hs_init</a>(3), <a href="/docs/linux/man/3-ck_hs_destroy/">ck_hs_destroy</a>(3), <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3), <a href="/docs/linux/man/3-ck_hs_iterator_init/">ck_hs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_hs_next/">ck_hs_next</a>(3), <a href="/docs/linux/man/3-ck_hs_put/">ck_hs_put</a>(3), <a href="/docs/linux/man/3-ck_hs_put_unique/">ck_hs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_hs_set/">ck_hs_set</a>(3), <a href="/docs/linux/man/3-ck_hs_fas/">ck_hs_fas</a>(3), <a href="/docs/linux/man/3-ck_hs_remove/">ck_hs_remove</a>(3), <a href="/docs/linux/man/3-ck_hs_grow/">ck_hs_grow</a>(3), <a href="/docs/linux/man/3-ck_hs_rebuild/">ck_hs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_hs_gc/">ck_hs_gc</a>(3), <a href="/docs/linux/man/3-ck_hs_count/">ck_hs_count</a>(3), <a href="/docs/linux/man/3-ck_hs_reset/">ck_hs_reset</a>(3), <a href="/docs/linux/man/3-ck_hs_reset_size/">ck_hs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_hs_stat/">ck_hs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
