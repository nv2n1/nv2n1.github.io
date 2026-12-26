---
title: "xkbcomputerowbounds(3)"
name: "xkbcomputerowbounds"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbcomputerowbounds/"
description: "XkbComputeRowBounds – Update the bounding box of a row"
---

<p>XkbComputeRowBounds – Update the bounding box of a row</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbComputeRowBounds (XkbGeometryPtr
    geom, XkbSectionPtr section,
    XkbRowPtr row);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>geom</i></dt> 
<dd>geometry that contains the section</dd> 
<dt><i>section</i></dt> 
<dd>section that contains the row</dd> 
<dt><i>row</i></dt> 
<dd>row to be examined and updated</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbComputeRowBounds</i> checks the bounds of all keys in the <i>row</i> and updates the bounding box of the row if necessary. <i>XkbComputeRowBounds</i> returns False if any of the arguments is NULL; otherwise, it returns True.</p>
