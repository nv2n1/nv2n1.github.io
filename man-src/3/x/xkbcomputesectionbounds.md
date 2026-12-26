---
title: "xkbcomputesectionbounds(3)"
name: "xkbcomputesectionbounds"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbcomputesectionbounds/"
description: "XkbComputeSectionBounds – Update the bounding box of a section"
---

<p>XkbComputeSectionBounds – Update the bounding box of a section</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbComputeSectionBounds (XkbGeometryPtr
    geom, XkbSectionPtr section);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>geom</i></dt> 
<dd>geometry that contains the section</dd> 
<dt><i>section</i></dt> 
<dd>section to be examined and updated</dd>
</dl> <h2>DESCRIPTION</h2><p> If you add or delete a row to or from a section, or if you change the geometry of any of the rows in that section, you may need to update the bounding box for that section.</p>
<p><i>XkbComputeSectionBounds</i> examines all the rows of the <i>section</i> and updates the bounding box of that section so that it contains all rows. <i>XkbComputeSectionBounds</i> returns False if any of the arguments is NULL; otherwise, it returns True.</p>
