---
title: "xpointinregion(3)"
name: "xpointinregion"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpointinregion/"
description: "XEmptyRegion, XEqualRegion, XPointInRegion, XRectInRegion – determine if regions are empty or equal"
---

<p>XEmptyRegion, XEqualRegion, XPointInRegion, XRectInRegion – determine if regions are empty or equal</p> <h2>SYNTAX</h2>
<p>Bool XEmptyRegion(Region <i>r</i>);</p>
<p>Bool XEqualRegion(Region <i>r1</i>, Region <i>r2</i>);</p>
<p>Bool XPointInRegion(Region <i>r</i>, int <i>x</i>, int <i>y</i>);</p>
<p>int XRectInRegion(Region <i>r</i>, int <i>x</i>, int <i>y</i>, unsigned int <i>width</i>, unsigned int <i>height</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>r</i></dt> 
<dd>Specifies the region.</dd> 
<dt><i>r1</i></dt> 
<dd></dd> 
<dt><i>r2</i></dt> 
<dd>Specify the two regions.</dd> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd>Specify the width and height, which define the rectangle.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates, which define the point or the coordinates of the upper-left corner of the rectangle.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XEmptyRegion</b> function returns <b>True</b> if the region is empty.</p>
<p>The <b>XEqualRegion</b> function returns <b>True</b> if the two regions have the same offset, size, and shape.</p>
<p>The <b>XPointInRegion</b> function returns <b>True</b> if the point (x, y) is contained in the region r.</p>
<p>The <b>XRectInRegion</b> function returns <b>RectangleIn</b> if the rectangle is entirely in the specified region, <b>RectangleOut</b> if the rectangle is entirely out of the specified region, and <b>RectanglePart</b> if the rectangle is partially in the specified region.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreateregion/">XCreateRegion</a></b>(3), <b><a href="/docs/linux/man/3-xintersectregion/">XIntersectRegion</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
