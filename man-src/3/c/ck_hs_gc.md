---

title: "ck_hs_gc(3)"
name: "ck_hs_gc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_hs_gc/"
description: "ck_hs_gc – perform maintenance on a hash set"
---

<p><code>ck_hs_gc</code> – perform maintenance on a hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_hs.h&gt;
bool
ck_hs_gc(ck_hs_t *hs, unsigned long cycles, unsigned long seed);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_hs_gc</code>(<var>3</var>) function will perform various maintenance routines on the hash set pointed to by <var>hs</var>, including defragmentation of probe sequences with respect to tombstones and in the case that the delete workload hint has been passed, recalculation of probe sequence bounds. The <var>cycles</var> argument is used to indicate how many hash set entries should be subject to attempted maintenance. If <var>cycles</var> is 0, then maintenance is performed on the complete hash set. The <var>seed</var> argument determines the start location of the maintenance process. If <var>cycles</var> is non-zero, it is recommended that <var>seed</var> is some random value. If the delete hint has been passed, the function will require an additional 12% of memory (with respect to existing memory usage of the set), until operation completion.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ck_hs_gc</code>(<var>3</var>) returns true and otherwise returns false on failure due to memory allocation failure.</p> <h2>ERRORS</h2>
<p>This function will only return false if there are internal memory allocation failures.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_hs_init/">ck_hs_init</a>(3), <a href="/docs/linux/man/3-ck_hs_move/">ck_hs_move</a>(3), <a href="/docs/linux/man/3-ck_hs_destroy/">ck_hs_destroy</a>(3), <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3), <a href="/docs/linux/man/3-ck_hs_iterator_init/">ck_hs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_hs_next/">ck_hs_next</a>(3), <a href="/docs/linux/man/3-ck_hs_get/">ck_hs_get</a>(3), <a href="/docs/linux/man/3-ck_hs_put/">ck_hs_put</a>(3), <a href="/docs/linux/man/3-ck_hs_put_unique/">ck_hs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_hs_grow/">ck_hs_grow</a>(3), <a href="/docs/linux/man/3-ck_hs_rebuild/">ck_hs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_hs_set/">ck_hs_set</a>(3), <a href="/docs/linux/man/3-ck_hs_fas/">ck_hs_fas</a>(3), <a href="/docs/linux/man/3-ck_hs_remove/">ck_hs_remove</a>(3), <a href="/docs/linux/man/3-ck_hs_count/">ck_hs_count</a>(3), <a href="/docs/linux/man/3-ck_hs_reset/">ck_hs_reset</a>(3), <a href="/docs/linux/man/3-ck_hs_reset_size/">ck_hs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_hs_stat/">ck_hs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
