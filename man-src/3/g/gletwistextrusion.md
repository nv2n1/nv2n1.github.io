---
title: "gleTwistExtrusion(3)"
name: "gletwistextrusion"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gletwistextrusion/"
description: "gleTwistExtrusion – Extrude arbitrary 2D contour along arbitrary 3D path, specifying local rotations (twists)."
---

<p>gleTwistExtrusion – Extrude arbitrary 2D contour along arbitrary 3D path, specifying local rotations (twists).</p> <h2>SYNTAX</h2>
<pre>void gleTwistExtrusion (int ncp,
                gleDouble contour[][2],
                gleDouble cont_normal[][2],
                gleDouble up[3],
                int npoints,
                gleDouble point_array[][3],
                float color_array[][3],
                gleDouble twist_array[]);</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ncp</i></dt> 
<dd>number of contour points</dd> 
<dt><i>contour</i></dt> 
<dd>2D contour</dd> 
<dt><i>cont_normal</i></dt> 
<dd>2D contour normals</dd> 
<dt><i>up</i></dt> 
<dd>up vector for contour</dd> 
<dt><i>npoints</i></dt> 
<dd>numpoints in poly-line</dd> 
<dt><i>point_array</i></dt> 
<dd>polyline vertices</dd> 
<dt><i>color_array</i></dt> 
<dd>colors at polyline verts</dd> 
<dt><i>twist_array</i></dt> 
<dd>contour twists (in degrees)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extrude arbitrary 2D contour along arbitrary 3D path, specifying local rotations (twists). As the contour is extruded, it will be twisted by the amount specified in the array &quot;twist_array&quot;. The angles are measured in degrees, and the rotation is about the origin of the contour coordinate system.</p>
<p>The argument &quot;contour&quot; specifies the 2D contour to be extruded, while the argument &quot;point_array&quot; specifies the path along which to extrude. The vector &quot;up&quot; defines the orientation of the contour y-axis in real 3D space.</p>
<p>Note that neither the very first segment, nor the very last segment are drawn. The first and last segments serve only to define the angle of the join at the very ends of the polyline. Thus, to draw one segment, three must be specified. To draw two segments, four must be specified, etc.</p>
<p>The normal array may be NULL. If it is, normal vectors will NOT be automatically generated, and the object will look terrible when lit.</p>
<p>The color array may be NULL. If NULL, the current color is used. If not NULL, the glColor3f() routine is used to set the color; therefore, specifying the glColorMaterial() subroutine before this primitive can be used to set diffuse, specular, ambient, etc. colors.</p>
 <h2>SEE ALSO</h2>
<p>gleExtrusion, gleSuperExtrusion</p> <h2>AUTHOR</h2>
<p>Linas Vepstas (linas@linas.org)</p>
