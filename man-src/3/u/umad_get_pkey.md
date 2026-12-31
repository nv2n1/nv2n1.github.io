---
title: "umad_get_pkey(3)"
name: "umad_get_pkey"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_get_pkey/"
description: "umad_get_pkey – get pkey index from umad buffer"
---

<p>umad_get_pkey – get pkey index from umad buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_get_pkey(void *umad);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_get_pkey()</b> gets the pkey index from the specified <i>umad</i> buffer.</p> <h2>RETURN VALUE</h2>
<p><b>umad_get_pkey()</b> returns value of pkey index (or zero if pkey index is not supported by user_mad interface).</p> <h2>AUTHOR</h2>
<dl> 
<dt>Sasha Khapyorsky &lt;sashak@voltaire.com&gt;</dt> 

</dl>
