---
title: "Context(3)"
name: "context"
section: "3"
letter: "c"
url: "/docs/linux/man/3-context/"
description: "vpCreateContext, vpDestroyContext – create/destroy a rendering context"
---

<p>vpCreateContext, vpDestroyContext – create/destroy a rendering context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpContext *</p><pre><code>vpCreateContext()</code></pre><p>void</p><pre><code>vpDestroyContext(vpc)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpCreateContext</b> returns a handle for a new rendering context. It contains default values for most of the rendering parameters.</p>
<p><b>vpDestroyContext</b> destroys a rendering context and frees the associated memory. Only data structures allocated by the library are freed; application-defined data structures that are referenced in the rendering context through a pointer are not freed (e.g. arrays of volume data and shading lookup tables). The application is responsible for keeping track of such data structures and freeing them when appropriate.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3)</p>
