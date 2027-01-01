---
title: "SoPickedPoint(3)"
name: "sopickedpoint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopickedpoint/"
description: "SoPickedPoint – represents point on surface of picked object"
---

<p>SoPickedPoint – represents point on surface of picked object</p> <h2>INHERITS FROM</h2>
<p>SoPickedPoint</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoPickedPoint.h&gt;</code></pre><p>Methods from class SoPickedPoint:</p><p>SoPickedPoint(const SoPickedPoint &amp;pp) ~SoPickedPoint() const SbVec3f &amp; getPoint() const const SbVec3f &amp; getNormal() const const SbVec4f &amp; getTextureCoords() const int getMaterialIndex() const SoPath * getPath() const SbBool isOnGeometry() const const SoDetail * getDetail(const SoNode *node = NULL) const const SbMatrix getObjectToWorld(const SoNode *node = NULL) const const SbMatrix getWorldToObject(const SoNode *node = NULL) const const SbMatrix getObjectToImage(const SoNode *node = NULL) const const SbMatrix getImageToObject(const SoNode *node = NULL) const const SbVec3f getObjectPoint(const SoNode *node = NULL) const const SbVec3f getObjectNormal(const SoNode *node = NULL) const const SbVec4f getObjectTextureCoords(const SoNode *node=NULL) const</p><h2>DESCRIPTION</h2>
<p>An <b>SoPickedPoint</b> represents a point on the surface of an object that was picked by applying an <b>SoRayPickAction</b> to a scene. It contains a path to the picked shape, the point of intersection, the surface normal and texture coordinates at that point, and other information.</p>
<p>Each node in the picked path may have a corresponding instance of a detail subclass. These detail instances are stored in the <b>SoPickedPoint</b>.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoPickedPoint</b><b>(const SoPickedPoint &amp;pp)</b> <br/> <br/> Copy constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoPickedPoint</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getPoint</b><b>() const</b> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getNormal</b><b>() const</b> <br/> <br/> <b>const SbVec4f &amp;	</b><b></b><b>getTextureCoords</b><b>() const</b> <br/> <br/> These return the intersection point and surface normal in world space, and the texture coordinates in image space.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getMaterialIndex</b><b>() const</b> <br/> <br/> Returns the index into the current set of materials of the material active at the intersection point. Note that if the materials are interpolated between vertices, the index will correspond to the material at one of the vertices.</p>
<p> <br/> <br/> <b>SoPath *	</b><b></b><b>getPath</b><b>() const</b> <br/> <br/> Returns the path to the object that was intersected.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isOnGeometry</b><b>() const</b> <br/> <br/> Returns whether the intersection is actually on the geometry of the character that was hit, as opposed to being on the bounding box. The pick style (see <b>SoPickStyle</b>) affects this decision.</p>
<p> <br/> <br/> <b>const SoDetail *	</b><b></b><b>getDetail</b><b>(const SoNode *node = NULL) const</b> <br/> <br/> Returns the detail that corresponds to the given node in the path returned by <b>getPath()</b>. If the node pointer is NULL (the default), the detail corresponding to the tail of the (full) path is returned.</p>
<p> <br/> <br/> <b>const SbMatrix	</b><b></b><b>getObjectToWorld</b><b>(const SoNode *node = NULL) const</b> <br/> <br/> <b>const SbMatrix	</b><b></b><b>getWorldToObject</b><b>(const SoNode *node = NULL) const</b> <br/> <br/> These return the transformation matrices between world space and the object space corresponding to the given node in the path. If the node pointer is NULL (the default), the matrix corresponding to the tail of the (full) path is returned.</p>
<p> <br/> <br/> <b>const SbMatrix	</b><b></b><b>getObjectToImage</b><b>(const SoNode *node = NULL) const</b> <br/> <br/> <b>const SbMatrix	</b><b></b><b>getImageToObject</b><b>(const SoNode *node = NULL) const</b> <br/> <br/> These return the texture transformation matrices between image space and the object space corresponding to the given node in the path. If the node pointer is NULL (the default), the matrix corresponding to the tail of the (full) path is returned.</p>
<p> <br/> <br/> <b>const SbVec3f	</b><b></b><b>getObjectPoint</b><b>(const SoNode *node = NULL) const</b> <br/> <br/> <b>const SbVec3f	</b><b></b><b>getObjectNormal</b><b>(const SoNode *node = NULL) const</b> <br/> <br/> <b>const SbVec4f	</b><b></b><b>getObjectTextureCoords</b><b>(const SoNode *node=NULL) const</b> <br/> <br/> These return the intersection point, surface normal, and texture coordinates in the object space corresponding to the given node in the path. If the node pointer is NULL (the default), the information corresponding to the tail of the (full) path is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>SoRayPickAction, SoPickStyle, SoDetail, SoPath</b></p>
