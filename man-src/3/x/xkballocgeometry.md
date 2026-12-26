---
title: "xkballocgeometry(3)"
name: "xkballocgeometry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkballocgeometry/"
description: "XkbAllocGeometry – Allocate an entire geometry"
---

<p>XkbAllocGeometry – Allocate an entire geometry</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbAllocGeometry (XkbDescPtr
    xkb, XkbGeometrySizesPtr sizes);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>keyboard description for which geometry is to be allocated</dd> 
<dt><i>sizes</i></dt> 
<dd>initial sizes for all geometry components</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides a number of functions to allocate and free subcomponents of a keyboard geometry. Use these functions to create or modify keyboard geometries. Note that these functions merely allocate space for the new element(s), and it is up to you to fill in the values explicitly in your code. These allocation functions increase <i>sz_*</i> but never touch <i>num_*</i> (unless there is an allocation failure, in which case they reset both <i>sz_*</i> and <i>num_*</i> to zero). These functions return Success if they succeed, BadAlloc if they are not able to allocate space, or BadValue if a parameter is not as expected.</p>
<p><i>XkbAllocGeometry</i> allocates a keyboard geometry and adds it to the keyboard description specified by <i>xkb.</i> The keyboard description should be obtained via the <i>XkbGetKeyboard</i> or <i>XkbAllocKeyboard</i> functions. The <i>sizes</i> parameter specifies the number of elements to be reserved for the subcomponents of the keyboard geometry and can be zero or more. These subcomponents include the <i>properties, colors, shapes, sections, and doodads.</i></p>
<p>To free an entire geometry, use <i>XkbFreeGeometry.</i></p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkballockeyboard/">XkbAllocKeyboard</a></b>(3), <b><a href="/docs/linux/man/3-xkbfreegeometry/">XkbFreeGeometry</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetkeyboard/">XkbGetKeyboard</a></b>(3)</p>
