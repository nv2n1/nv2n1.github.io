---
title: "xkballocgeomshapes(3)"
name: "xkballocgeomshapes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkballocgeomshapes/"
description: "XkbAllocGeomShapes – Allocate space for an arbitrary number of geometry shapes"
---

<p>XkbAllocGeomShapes – Allocate space for an arbitrary number of geometry shapes</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbAllocGeomShapes (XkbGeometryPtr
    geom, int num_needed);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>geom</i></dt> 
<dd>geometry for which shapes should be allocated</dd> 
<dt><i>num_needed</i></dt> 
<dd>number of new shapes required</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides a number of functions to allocate and free subcomponents of a keyboard geometry. Use these functions to create or modify keyboard geometries. Note that these functions merely allocate space for the new element(s), and it is up to you to fill in the values explicitly in your code. These allocation functions increase <i>sz_*</i> but never touch <i>num_*</i> (unless there is an allocation failure, in which case they reset both <i>sz_*</i> and <i>num_*</i> to zero). These functions return Success if they succeed, BadAlloc if they are not able to allocate space, or BadValue if a parameter is not as expected.</p>
<p><i>XkbAllocGeomShapes</i> allocates space for <i>num_needed</i> shapes in the specified geometry <i>geom.</i> The shapes are not initialized.</p>
<p>To free geometry shapes, use <i>XkbFreeGeomShapes.</i></p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbfreegeomshapes/">XkbFreeGeomShapes</a></b>(3)</p>
