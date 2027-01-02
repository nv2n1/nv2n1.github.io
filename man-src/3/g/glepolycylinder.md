---
title: "glePolyCylinder(3)"
name: "glepolycylinder"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glepolycylinder/"
description: "glePolyCylinder – Draw polycylinder, specified as a polyline."
---

<p>glePolyCylinder – Draw polycylinder, specified as a polyline.</p> <h2>SYNTAX</h2>
<pre>void glePolyCylinder(int npoints,
                     gleDouble point_array[][3],
                     float color_array[][3],
                     gleDouble radius);</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>npoints</i></dt> 
<dd>numpoints in poly-line</dd> 
<dt><i>point_array</i></dt> 
<dd>polyline vertices</dd> 
<dt><i>color_array</i></dt> 
<dd>colors at polyline verts</dd> 
<dt><i>radius</i></dt> 
<dd>cylinder radius</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Draw polycylinder, specified as a polyline.</p>
<p>Note that neither the very first segment, nor the very last segment are drawn. The first and last segments serve only to define the angle of the join at the very ends of the polyline. Thus, to draw one segment, three must be specified. To draw two segments, four must be specified, etc.</p>
<p>The color array may be NULL. If NULL, the current color is used. If not NULL, the glColor3f() routine is used to set the color; therefore, specifying the glColorMaterial() subroutine before this primitive can be used to set diffuse, specular, ambient, etc. colors.</p>
<p>By default, the cross-section of the cylinder is drawn as a 20-sided polygon. This number can be changed using the gleSetNumSides() routine.</p>
 <h2>SEE ALSO</h2>
<p>glePolyCone, gleSetNumSides</p> <h2>AUTHOR</h2>
<p>Linas Vepstas (linas@linas.org)</p>
