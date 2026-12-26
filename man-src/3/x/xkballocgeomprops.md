---
title: "xkballocgeomprops(3)"
name: "xkballocgeomprops"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkballocgeomprops/"
description: "XkbAllocGeomProps – Allocate geometry properties"
---

<p>XkbAllocGeomProps – Allocate geometry properties</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbAllocGeomProps (XkbGeometryPtr
    geom, int num_needed);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>geom</i></dt> 
<dd>geometry for which properties should be allocated</dd> 
<dt><i>num_needed</i></dt> 
<dd>number of new properties required</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides a number of functions to allocate and free subcomponents of a keyboard geometry. Use these functions to create or modify keyboard geometries. Note that these functions merely allocate space for the new element(s), and it is up to you to fill in the values explicitly in your code. These allocation functions increase <i>sz_*</i> but never touch <i>num_*</i> (unless there is an allocation failure, in which case they reset both <i>sz_*</i> and <i>num_*</i> to zero). These functions return Success if they succeed, BadAlloc if they are not able to allocate space, or BadValue if a parameter is not as expected.</p>
<p><i>XkbAllocGeomProps</i> allocates space for <i>num_needed</i> properties and adds them to the specified geometry <i>geom.</i> No initialization of the properties is done. A geometry property associates an arbitrary string with an equally arbitrary name. Geometry properties can be used to provide hints to programs that display images of keyboards, but they are not interpreted by Xkb. No other geometry structures refer to geometry properties.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl>
