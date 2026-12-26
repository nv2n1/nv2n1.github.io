---
title: "xkballocgeomsections(3)"
name: "xkballocgeomsections"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkballocgeomsections/"
description: "XkbAllocGeomSections – Allocate geometry sections"
---

<p>XkbAllocGeomSections – Allocate geometry sections</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbAllocGeomSections (XkbGeometryPtr
    geom, int num_needed);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>geom</i></dt> 
<dd>geometry for which sections should be allocated</dd> 
<dt><i>num_needed</i></dt> 
<dd>number of new sections required</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides a number of functions to allocate and free subcomponents of a keyboard geometry. Use these functions to create or modify keyboard geometries. Note that these functions merely allocate space for the new element(s), and it is up to you to fill in the values explicitly in your code. These allocation functions increase <i>sz_*</i> but never touch <i>num_*</i> (unless there is an allocation failure, in which case they reset both <i>sz_*</i> and <i>num_*</i> to zero). These functions return Success if they succeed, BadAlloc if they are not able to allocate space, or BadValue if a parameter is not as expected.</p>
<p><i>XkbAllocGeomSections</i> allocates <i>num_needed</i> sections and adds them to the geometry <i>geom.</i> No initialization of the sections is done.</p>
<p>To free geometry sections, use <i>XkbFreeGeomSections.</i></p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbfreegeomsections/">XkbFreeGeomSections</a></b>(3)</p>
