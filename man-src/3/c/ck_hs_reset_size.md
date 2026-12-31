---

title: "ck_hs_reset_size(3)"
name: "ck_hs_reset_size"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_hs_reset_size/"
description: "ck_hs_reset_size – remove all keys from a hash set"
---

<p><code>ck_hs_reset_size</code> – remove all keys from a hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_hs.h&gt;
bool
ck_hs_reset_size(ck_hs_t *hs, unsigned long size);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_hs_reset_size</code>(<var>3</var>) function will remove all keys stored in the hash set pointed to by the <var>hs</var> argument and create a new generation of the hash set that is preallocated for <var>size</var> entries.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>ck_hs_reset_size</code>(<var>3</var>) will return true and will otherwise return false on failure. This function will only fail if a replacement hash set could not be allocated internally.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>hs</var> is uninitialized. Behavior is undefined if this function is called by a non-writer thread.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_hs_init/">ck_hs_init</a>(3), <a href="/docs/linux/man/3-ck_hs_move/">ck_hs_move</a>(3), <a href="/docs/linux/man/3-ck_hs_destroy/">ck_hs_destroy</a>(3), <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3), <a href="/docs/linux/man/3-ck_hs_iterator_init/">ck_hs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_hs_next/">ck_hs_next</a>(3), <a href="/docs/linux/man/3-ck_hs_get/">ck_hs_get</a>(3), <a href="/docs/linux/man/3-ck_hs_put/">ck_hs_put</a>(3), <a href="/docs/linux/man/3-ck_hs_put_unique/">ck_hs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_hs_set/">ck_hs_set</a>(3), <a href="/docs/linux/man/3-ck_hs_fas/">ck_hs_fas</a>(3), <a href="/docs/linux/man/3-ck_hs_remove/">ck_hs_remove</a>(3), <a href="/docs/linux/man/3-ck_hs_grow/">ck_hs_grow</a>(3), <a href="/docs/linux/man/3-ck_hs_gc/">ck_hs_gc</a>(3), <a href="/docs/linux/man/3-ck_hs_rebuild/">ck_hs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_hs_count/">ck_hs_count</a>(3), <a href="/docs/linux/man/3-ck_hs_reset/">ck_hs_reset</a>(3), <a href="/docs/linux/man/3-ck_hs_stat/">ck_hs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
