---
title: "mdex_put(3)"
name: "mdex_put"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdex_put/"
description: "mdex_put – insert an entry into a multicast index"
---

<p>mdex_put – insert an entry into a multicast index</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mdex.h&gt;
int mdex_put(mdex_t *mdex, unsigned char *hash, size_t hashlen, mdex_entry_t *entry);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mdex_put</b> function stores the value of <i>entry</i> in the multicast index <i>mdex</i>, using <i>hash</i> (of length <i>hashlen</i>) as the key.</p>
<p><i>entry</i> may be NULL, and an entry will still be created.</p> <h2>RETURN VALUE</h2>
<p><b>mdex_put</b>() returns zero on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument. Both <i>mdex</i> and <i>hash</i> are required (not NULL), and <i>hashlen</i> &gt; 0.</dd>
</dl>
<p><b>ENOMEM</b> Not enough space/cannot allocate memory (POSIX.1-2001).</p> <h2>SEE ALSO</h2>
<p><b>mdex_init</b>(3), <b>mdex_free</b>(3), <b>mdex_get</b>(3), <b>mdex_del</b>(3), <b>lc_share</b>(3)</p>
