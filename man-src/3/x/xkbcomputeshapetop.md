---
title: "xkbcomputeshapetop(3)"
name: "xkbcomputeshapetop"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbcomputeshapetop/"
description: "XkbComputeShapeTop – Determines the bounding box of the top surface of a shape"
---

<p>XkbComputeShapeTop – Determines the bounding box of the top surface of a shape</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbComputeShapeTop (XkbShapePtr
    shape, XkbBoundsPtr bounds_rtrn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>shape</i></dt> 
<dd>shape to be examined</dd> 
<dt><i>bounds_rtrn</i></dt> 
<dd>backfilled with the bounding box for the shape</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides a number of convenience functions to help use a keyboard geometry. These include functions to return the bounding box of a shape's top surface and to update the bounding box of a shape row or section.</p>
<p>A shape is made up of a number of outlines. Each outline is a polygon made up of a number of points. The bounding box of a shape is a rectangle that contains all the outlines of that shape.</p>
<p><i>XkbComputeShapeTop</i> returns a BoundsRec that contains two x and y coordinates. These coordinates describe the corners of a rectangle that contains the outline that describes the top surface of the shape. The top surface is defined to be the approximating outline if the <i>approx</i> field of <i>shape</i> is not NULL. If <i>approx</i> is NULL, the top surface is defined as the last outline in the <i>shape's</i> array of outlines. <i>XkbComputeShapeTop</i> returns False if <i>shape</i> is NULL or if there are no outlines for the shape; otherwise, it returns True.</p> <h2>STRUCTURES</h2>
<pre>typedef struct _XkbBounds {
	short	x1,y1;	/* upper left corner of the bounds, in mm/10 */
	short	x2,y2;	/* lower right corner of the bounds, in mm/10 */
} XkbBoundsRec, *XkbBoundsPtr;
</pre>
