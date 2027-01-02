---
title: "mdex_free(3)"
name: "mdex_free"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdex_free/"
description: "mdex_init, mtree_free – initialize and free a multicast index"
---

<p>mdex_init, mtree_free – initialize and free a multicast index</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mdex.h&gt;
mdex_t *mdex_init(size_t entries);
void mdex_free(mdex_t *mdex);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mdex_init</b> function initializes a multicast index.</p>
<p><i>entries</i> gives the initial number of entries to allocate. This is just a hint for initial memory allocation, and the index will be resized as required.</p> <h2>RETURN VALUE</h2>
<p><b>mdex_init</b>() returns a pointer to a <i>mdex_t</i> handle, which should be freed by passing to <b>mdex_free</b>() when done. On error, NULL is returned, and <i>errno</i> is set to indicate the error.</p>
<p>The <b>mdex_free</b>() function returns no value, and preserves <i>errno</i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough space/cannot allocate memory (POSIX.1-2001).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mdex_get</b>(3), <b>mdex_put</b>(3), <b>mdex_del</b>(3)</p>
