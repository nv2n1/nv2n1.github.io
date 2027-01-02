---
title: "SoTriangleStripSet(3)"
name: "sotrianglestripset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotrianglestripset/"
description: "SoTriangleStripSet – triangle strip set shape node"
---

<p>SoTriangleStripSet – triangle strip set shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape &gt; SoNonIndexedShape &gt; SoTriangleStripSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTriangleStripSet.h&gt;</code></pre><p>Fields from class SoTriangleStripSet:</p><p>SoMFInt32 numVertices</p><p>Fields from class SoNonIndexedShape:</p><p>SoSFInt32 startIndex</p><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoTriangleStripSet:</p><pre><code>SoTriangleStripSet()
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
<p>This shape node constructs triangle strips out of vertices. The vertices may be specified in the <b>vertexProperty</b> field (from <b>SoVertexShape</b>), or by the current inherited coordinates. For optimal performance, the <b>vertexProperty</b> field is recommended.</p>
<p><b>SoTriangleStripSet</b> is one of the fastest ways of drawing polygonal objects in Inventor. It uses the current coordinates, in order, starting with the first one. The values in the <b>numVertices</b> field indicate the number of vertices to use for each triangle strip in the set. The number of values in this field determines the number of strips.</p>
<p>For example, if <b>numVertices</b> has the values [3,5], coordinates 1, 2, and 3 would be used for the first triangle strip and coordinates 4, 5, 6, 7, and 8 would be used for the second strip. This would result in 1 triangle in the first strip and 3 in the second.</p>
<p>The coordinates of the strips are transformed by the current cumulative transformation. The strips are drawn with the current light model and drawing style.</p>
<p>Treatment of the current material and normal binding is as follows: The <b>PER_PART</b> binding specifies a material or normal for each strip of the set. The <b>PER_FACE</b> binding specifies a material or normal for each triangle. The <b>_INDEXED</b> bindings are equivalent to their non-indexed counterparts. The default normal binding is <b>PER_VERTEX</b>. The default material binding is <b>OVERALL</b>.</p>
<p>If any normals (or materials) are specified, Inventor assumes you provide the correct number of them, as indicated by the binding. You will see unexpected results if you specify fewer normals (or materials) than the shape requires. If no normals are specified, they will be generated automatically.</p> <h2>FIELDS</h2><p><b>SoMFInt32	</b><b></b><b>numVertices</b> <br/> <br/> Number of vertices in each triangle strip. The number of strips is equal to the number of values in this field.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTriangleStripSet</b><b>()</b> <br/> <br/> Creates a triangle strip set node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws a strip set based on the current coordinates, normals, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks on the strip set based on the current coordinates and transformation. Details about the intersection are returned in an <b>SoFaceDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all vertices of the strip set with the current transformation applied to them. Sets the center to the average of the coordinates of all vertices.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle forming the strips of the set.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TriangleStripSet {</b>
vertexProperty	NULL
startIndex	0
numVertices	-1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCoordinate3, SoDrawStyle, SoFaceDetail, SoFaceSet, SoIndexedTriangleStripSet, SoQuadMesh, SoVertexProperty</b></p>
