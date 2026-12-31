---

title: "ck_rhs_gc(3)"
name: "ck_rhs_gc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_gc/"
description: "ck_rhs_gc – perform maintenance on a hash set"
---

<p><code>ck_rhs_gc</code> – perform maintenance on a hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
bool
ck_rhs_gc(ck_rhs_t *hs);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_gc</code>(<var>3</var>) function will perform various maintenance routines on the hash set pointed to by <var>hs</var>, including recalculating the maximum number of probes.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ck_rhs_gc</code>(<var>3</var>) returns true and otherwise returns false on failure due to memory allocation failure.</p> <h2>ERRORS</h2>
<p>This function will only return false if there are internal memory allocation failures.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
