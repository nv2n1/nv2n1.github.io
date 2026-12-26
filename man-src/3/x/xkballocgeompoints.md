---
title: "xkballocgeompoints(3)"
name: "xkballocgeompoints"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkballocgeompoints/"
description: "XkbAllocGeomPoints – Allocate points in an outline"
---

<p>XkbAllocGeomPoints – Allocate points in an outline</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbAllocGeomPoints (XkbOutlinePtr
    outline, int num_needed);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>outline</i></dt> 
<dd>outline for which points should be allocated</dd> 
<dt><i>num_needed</i></dt> 
<dd>number of new points required</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides a number of functions to allocate and free subcomponents of a keyboard geometry. Use these functions to create or modify keyboard geometries. Note that these functions merely allocate space for the new element(s), and it is up to you to fill in the values explicitly in your code. These allocation functions increase <i>sz_*</i> but never touch <i>num_*</i> (unless there is an allocation failure, in which case they reset both <i>sz_*</i> and <i>num_*</i> to zero). These functions return Success if they succeed, BadAlloc if they are not able to allocate space, or BadValue if a parameter is not as expected.</p>
<p><i>XkbAllocGeomPoints</i> allocates space for <i>num_needed</i> points in the specified <i>outline.</i> The points are not initialized.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl>
