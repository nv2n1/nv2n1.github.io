---
title: "umad_alloc(3)"
name: "umad_alloc"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_alloc/"
description: "umad_alloc – allocate memory for umad buffers"
---

<p>umad_alloc – allocate memory for umad buffers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
void * umad_alloc(int num, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_alloc()</b> allocates memory for an array of <i>num</i> umad buffers of <i>size</i> bytes. Note that <i>size</i> should include the <b>umad_size()</b> plus the length (MAD_BLOCK_SIZE for normal MADs or the length returned from <b>umad_recv()</b> for RMPP MADs).</p> <h2>RETURN VALUE</h2>
<p><b>umad_alloc()</b> returns NULL if out of memory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_free/">umad_free</a></b>(3)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
