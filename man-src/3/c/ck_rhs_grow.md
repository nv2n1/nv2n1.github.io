---

title: "ck_rhs_grow(3)"
name: "ck_rhs_grow"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_grow/"
description: "ck_rhs_grow – enlarge hash set capacity"
---

<p><code>ck_rhs_grow</code> – enlarge hash set capacity</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
bool
ck_rhs_grow(ck_rhs_t *hs, unsigned long capacity);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_grow</code>(<var>3</var>) function will resize the hash set in order to be able to store at least the number of entries specified by <var>capacity</var> at a load factor of one. The default hash set load factor is 0.5. If you wish to minimize the likelihood of memory allocations for a hash set meant to store n entries, then specify a <var>capacity</var> of 2n. The default behavior of ck_rhs is to round <var>capacity</var> to the next power of two if it is not already a power of two.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ck_rhs_grow</code>(<var>3</var>) returns true and otherwise returns false on failure.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>hs</var> is uninitialized. This function will only return false if there are internal memory allocation failures.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
