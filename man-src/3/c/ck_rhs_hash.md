---
title: "ck_rhs_hash(3)"
name: "ck_rhs_hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_hash/"
description: "CK_RHS_HASH – invoke hash function with hash set seed"
---

<p><code>CK_RHS_HASH</code> – invoke hash function with hash set seed</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
unsigned long
CK_RHS_HASH(ck_rhs_t *hs, ck_rhs_hash_cb_t *hf, const void *key);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>CK_RHS_HASH</code>(<var>3</var>) macro will invoke the hash function pointed to by the <var>hf</var> argument with the seed value associated with <var>hs</var> and the key pointer specified by the <var>key</var> argument.</p> <h2>RETURN VALUES</h2>
<p>This function will return the value returned by the <var>hf</var> function.</p> <h2>ERRORS</h2>
<p>It is expected <var>hs</var> was previously initialized via <code>ck_rhs_init</code>(<var>3</var>).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
