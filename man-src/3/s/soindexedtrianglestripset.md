---
title: "SoIndexedTriangleStripSet(3)"
name: "soindexedtrianglestripset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soindexedtrianglestripset/"
description: "SoIndexedTriangleStripSet – indexed triangle strip set shape node"
---

<p>SoIndexedTriangleStripSet – indexed triangle strip set shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape &gt; SoIndexedShape &gt; SoIndexedTriangleStripSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoIndexedTriangleStripSet.h&gt;</code></pre><p>Fields from class SoIndexedShape:</p><p>SoMFInt32 coordIndex SoMFInt32 materialIndex SoMFInt32 normalIndex SoMFInt32 textureCoordIndex</p><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoIndexedTriangleStripSet:</p><pre><code>SoIndexedTriangleStripSet()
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
<p>This shape node constructs triangle strips out of vertices located at the coordinates specified in the <b>vertexProperty</b> field (from <b>SoVertexShape</b>), or the current inherited coordinates. For optimal performance, the <b>vertexProperty</b> field is recommended.</p>
<p><b>SoIndexedTriangleStripSet</b> uses the indices in the <b>coordIndex</b> field (from <b>SoIndexedShape</b>) to specify the vertices of the triangle strips. An index of <b>SO_END_STRIP_INDEX</b> (-1) indicates that the current strip has ended and the next one begins.</p>
<p>The vertices of the faces are transformed by the current transformation matrix. The faces are drawn with the current light model and drawing style.</p>
<p>Treatment of the current material and normal binding is as follows: <b>PER_PART</b> specifies a material or normal per strip. <b>PER_FACE</b> binding specifies a material or normal for each triangle. <b>PER_VERTEX</b> specifies a material or normal for each vertex. The corresponding <b>_INDEXED</b> bindings are the same, but use the <b>materialIndex</b> or <b>normalIndex</b> indices (see <b>SoIndexedShape</b>). The default material binding is <b>OVERALL</b>. The default normal binding is <b>PER_VERTEX_INDEXED</b></p>
<p>If any normals (or materials) are specified, Inventor assumes you provide the correct number of them, as indicated by the binding. You will see unexpected results if you specify fewer normals (or materials) than the shape requires. If no normals are specified, they will be generated automatically.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoIndexedTriangleStripSet</b><b>()</b> <br/> <br/> Creates an indexed triangle strip set node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws a strip set based on the current coordinates, normals, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks on the strip set based on the current coordinates and transformation. Details about the intersection are returned in an <b>SoFaceDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all vertices of the strip set with the current transformation applied to them. Sets the center to the average of the coordinates of all vertices.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle forming the strips of the set.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>IndexedTriangleStripSet {</b>
vertexProperty	NULL
coordIndex	0
materialIndex	-1
normalIndex	-1
textureCoordIndex	-1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCoordinate3, SoDrawStyle, SoFaceDetail, SoIndexedFaceSet, SoTriangleStripSet, SoVertexProperty</b></p>
