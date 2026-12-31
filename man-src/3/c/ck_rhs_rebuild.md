---

title: "ck_rhs_rebuild(3)"
name: "ck_rhs_rebuild"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_rebuild/"
description: "ck_rhs_rebuild – rebuild a hash set"
---

<p><code>ck_rhs_rebuild</code> – rebuild a hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
bool
ck_rhs_rebuild(ck_rhs_t *hs);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_rebuild</code>(<var>3</var>) function will regenerate the hash set pointed to by <var>hs</var>. This has the side-effect of pruning degradatory side-effects of workloads that are delete heavy. The regenerated hash set should have shorter probe sequences on average. This operation will require a significant amount of memory and is free to allocate a duplicate hash set in the rebuild process.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ck_rhs_rebuild</code>(<var>3</var>) returns true and otherwise returns false on failure.</p> <h2>ERRORS</h2>
<p>This function will only return false if there are internal memory allocation failures.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
