---
title: "umad_get_mad(3)"
name: "umad_get_mad"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_get_mad/"
description: "umad_get_mad – get the MAD pointer of a umad buffer"
---

<p>umad_get_mad – get the MAD pointer of a umad buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
void * umad_get_mad(void *umad);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_get_mad()</b> returns a pointer to the MAD contained within the <i>umad</i> buffer.</p> <h2>RETURN VALUE</h2>
<p><b>umad_get_mad()</b> returns a pointer to the MAD contained within the supplied <i>umad</i> buffer.</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
