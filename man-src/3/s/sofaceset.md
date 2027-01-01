---
title: "SoFaceSet(3)"
name: "sofaceset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sofaceset/"
description: "SoFaceSet – polygonal face shape node"
---

<p>SoFaceSet – polygonal face shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape &gt; SoNonIndexedShape &gt; SoFaceSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoFaceSet.h&gt;</code></pre><p>Fields from class SoFaceSet:</p><p>SoMFInt32 numVertices</p><p>Fields from class SoNonIndexedShape:</p><p>SoSFInt32 startIndex</p><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoFaceSet:</p><pre><code>SoFaceSet()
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
<p>This node represents a 3D shape formed by constructing faces (polygons) from vertices located at the coordinates specified in the <b>vertexProperty</b> field (from <b>SoVertexShape</b>), or the current inherited state. For optimal performance, the <b>vertexProperty</b> field is recommended.</p>
<p><b>SoFaceSet</b> uses the coordinates in order, starting with the first one. Each face has a number of vertices specified by a value in the <b>numVertices</b> field. For example, an <b>SoFaceSet</b> with <b>numVertices</b> of [3,4,4] would use coordinates 1, 2, and 3 for the first face, coordinates 4, 5, 6, and 7 for the second face, and coordinates 8, 9, 10, and 11 for the third. For improved performance, arrange all the faces with only 3 vertices at beginning of the list, then all faces with 4 vertices, and finally all other faces.</p>
<p>The number of values in the <b>numVertices</b> field indicates the number of faces in the set.</p>
<p>The coordinates of the face set are transformed by the current cumulative transformation. The faces are drawn with the current light model and drawing style.</p>
<p>Treatment of the current material and normal binding is as follows: The <b>PER_PART</b> and <b>PER_FACE</b> bindings specify a material or normal for each face. The <b>_INDEXED</b> bindings are equivalent to their non-indexed counterparts. The default material binding is <b>OVERALL</b>. The default normal binding is <b>PER_VERTEX</b>.</p>
<p>If any normals (or materials) are specified, Inventor assumes you provide the correct number of them, as indicated by the binding. You will see unexpected results if you specify fewer normals (or materials) than the shape requires. If no normals are specified, they will be generated automatically.</p> <h2>FIELDS</h2><p><b>SoMFInt32	</b><b></b><b>numVertices</b> <br/> <br/> Number of vertices per face.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoFaceSet</b><b>()</b> <br/> <br/> Creates a face set node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws faces based on the current coordinates, normals, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks faces based on the current coordinates and transformation. Details about the intersection are returned in an <b>SoFaceDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all vertices of the face set with the current transformation applied to them. Sets the center to the average of the coordinates of all vertices.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle generated from each face in the set.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>FaceSet {</b>
vertexProperty	NULL
startIndex	0
numVertices	-1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCoordinate3, SoDrawStyle, SoIndexedFaceSet, SoFaceDetail, SoVertexProperty</b></p>
