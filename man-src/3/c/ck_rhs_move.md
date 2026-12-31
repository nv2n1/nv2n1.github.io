---

title: "ck_rhs_move(3)"
name: "ck_rhs_move"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_move/"
description: "ck_rhs_move – move one from hash set to another"
---

<p><code>ck_rhs_move</code> – move one from hash set to another</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
bool
ck_rhs_move(ck_rhs_t *destination, ck_rhs_t *source, ck_rhs_hash_cb_t *hash_cb, ck_rhs_compare_cb_t *compare_cb, struct ck_malloc *m);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_move</code>(<var>3</var>) function will initialize <var>source</var> from <var>destination</var>. The hash function is set to <var>hash_cb</var>, comparison function to <var>compare_cb</var> and the allocator callbacks to <var>m</var>. Further modifications to <var>source</var> will result in undefined behavior. Concurrent <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3) and <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3) operations to <var>source</var> are legal until the next write operation to <var>destination</var>.</p>
<p>This operation moves ownership from one hash set object to another and re-assigns callback functions to developer-specified values. This allows for dynamic configuration of allocation callbacks and is necessary for use-cases involving executable code which may be unmapped underneath the hash set.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion <code>ck_rhs_move</code>(<var>3</var>) returns true and otherwise returns false to indicate an error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
