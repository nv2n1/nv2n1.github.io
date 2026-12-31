---
title: "ck_hs_hash(3)"
name: "ck_hs_hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_hs_hash/"
description: "CK_HS_HASH – invoke hash function with hash set seed"
---

<p><code>CK_HS_HASH</code> – invoke hash function with hash set seed</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_hs.h&gt;
unsigned long
CK_HS_HASH(ck_hs_t *hs, ck_hs_hash_cb_t *hf, const void *key);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>CK_HS_HASH</code>(<var>3</var>) macro will invoke the hash function pointed to by the <var>hf</var> argument with the seed value associated with <var>hs</var> and the key pointer specified by the <var>key</var> argument.</p> <h2>RETURN VALUES</h2>
<p>This function will return the value returned by the <var>hf</var> function.</p> <h2>ERRORS</h2>
<p>It is expected <var>hs</var> was previously initialized via <code>ck_hs_init</code>(<var>3</var>).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_hs_init/">ck_hs_init</a>(3), <a href="/docs/linux/man/3-ck_hs_destroy/">ck_hs_destroy</a>(3), <a href="/docs/linux/man/3-ck_hs_iterator_init/">ck_hs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_hs_next/">ck_hs_next</a>(3), <a href="/docs/linux/man/3-ck_hs_get/">ck_hs_get</a>(3), <a href="/docs/linux/man/3-ck_hs_put/">ck_hs_put</a>(3), <a href="/docs/linux/man/3-ck_hs_set/">ck_hs_set</a>(3), <a href="/docs/linux/man/3-ck_hs_remove/">ck_hs_remove</a>(3), <a href="/docs/linux/man/3-ck_hs_grow/">ck_hs_grow</a>(3), <a href="/docs/linux/man/3-ck_hs_count/">ck_hs_count</a>(3), <a href="/docs/linux/man/3-ck_hs_reset/">ck_hs_reset</a>(3), <a href="/docs/linux/man/3-ck_hs_stat/">ck_hs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
