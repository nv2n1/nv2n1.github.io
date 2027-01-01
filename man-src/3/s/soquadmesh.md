---
title: "SoQuadMesh(3)"
name: "soquadmesh"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soquadmesh/"
description: "SoQuadMesh – quadrilateral mesh shape node"
---

<p>SoQuadMesh – quadrilateral mesh shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape &gt; SoNonIndexedShape &gt; SoQuadMesh</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoQuadMesh.h&gt;</code></pre><p>Fields from class SoQuadMesh:</p><p>SoSFInt32 verticesPerColumn SoSFInt32 verticesPerRow</p><p>Fields from class SoNonIndexedShape:</p><p>SoSFInt32 startIndex</p><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoQuadMesh:</p><pre><code>SoQuadMesh()
static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
SbBool set(const char *fieldDataString)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p>This shape node constructs quadrilaterals out of vertices. The vertices may be specified in the <b>vertexProperty</b> field (from <b>SoVertexShape</b>), or by the current inherited coordinates. For optimal performance, the <b>vertexProperty</b> field is recommended.</p>
<p><b>SoQuadMesh</b> uses the coordinates, in order, starting with the first one. The number of vertices in the columns and rows of the mesh are specified by the <b>verticesPerColumn</b> and <b>verticesPerRow</b> fields. (Note that these numbers are 1 greater than the number of quadrilaterals per row and per column.)</p>
<p>For example, an <b>SoQuadMesh</b> with <b>verticesPerColumn</b> of 3, and <b>verticesPerRow</b> of 4 would use coordinates 1, 2, 3, and 4 for the first row of vertices, coordinates 5, 6, 7, and 8 for the second row, and coordinates 9, 10, 11, and 12 for the third (last) row. The result is a mesh of 3 quadrilaterals across by 2 down. Note: non-planar quadrilaterals formed by a quad mesh may cause interesting but unpredictable results.</p>
<p>The coordinates of the mesh are transformed by the current cumulative transformation. The mesh is drawn with the current light model and drawing style.</p>
<p>Treatment of the current material and normal binding is as follows: The <b>PER_PART</b> binding specifies a material or normal for each row of the mesh. The <b>PER_FACE</b> binding specifies a material or normal for each quadrilateral. The <b>_INDEXED</b> bindings are equivalent to their non-indexed counterparts. The default material binding is <b>OVERALL</b>. The default normal binding is <b>PER_VERTEX</b>.</p>
<p>If any normals (or materials) are specified, Inventor assumes you provide the correct number of them, as indicated by the binding. You will see unexpected results if you specify fewer normals (or materials) than the shape requires. If no normals are specified, they will be generated automatically.</p> <h2>FIELDS</h2><p><b>SoSFInt32	</b><b></b><b>verticesPerColumn</b> <br/> <br/> <b>SoSFInt32	</b><b></b><b>verticesPerRow</b> <br/> <br/> Number of vertices per column and row.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoQuadMesh</b><b>()</b> <br/> <br/> Creates a quadrilateral mesh node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws a mesh based on the current coordinates, normals, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks on the mesh based on the current coordinates and transformation. Details about the intersection are returned in an <b>SoFaceDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all vertices of the mesh with the current transformation applied to them. Sets the center to the average of the coordinates of all vertices.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle forming the quadrilaterals of the mesh.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>QuadMesh {</b>
vertexProperty	NULL
startIndex	0
verticesPerColumn	1
verticesPerRow	1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCoordinate3, SoDrawStyle, SoFaceDetail, SoFaceSet, SoTriangleStripSet, SoVertexProperty</b></p>
