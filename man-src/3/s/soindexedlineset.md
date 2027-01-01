---
title: "SoIndexedLineSet(3)"
name: "soindexedlineset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soindexedlineset/"
description: "SoIndexedLineSet – indexed polyline shape node"
---

<p>SoIndexedLineSet – indexed polyline shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape &gt; SoIndexedShape &gt; SoIndexedLineSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoIndexedLineSet.h&gt;</code></pre><p>Fields from class SoIndexedShape:</p><p>SoMFInt32 coordIndex SoMFInt32 materialIndex SoMFInt32 normalIndex SoMFInt32 textureCoordIndex</p><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoIndexedLineSet:</p><pre><code>SoIndexedLineSet()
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
<p>This node represents a 3D shape formed by constructing polylines from vertices located at the coordinates specified in the <b>vertexProperty</b> field (from <b>SoVertexShape</b>), or the current inherited coordinates. For optimal performance, the <b>vertexProperty</b> field is recommended.</p>
<p><b>SoIndexedLineSet</b> uses the indices in the <b>coordIndex</b> field (from <b>SoIndexedShape</b>) to specify the polylines. An index of <b>SO_END_LINE_INDEX</b> (-1) indicates that the current polyline has ended and the next one begins.</p>
<p>The coordinates of the line set are transformed by the current cumulative transformation. The lines are drawn with the current light model and drawing style (drawing style <b>FILLED</b> is treated as <b>LINES</b>).</p>
<p>Treatment of the current material and normal binding is as follows: The <b>PER_PART</b> binding specifies a material or normal for each segment of the line. The <b>PER_FACE</b> binding specifies a material or normal for each polyline. <b>PER_VERTEX</b> specifies a material or normal for each vertex. The corresponding <b>_INDEXED</b> bindings are the same, but use the <b>materialIndex</b> or <b>normalIndex</b> indices (see <b>SoIndexedShape</b>). The default material binding is <b>OVERALL</b>. The default normal binding is <b>PER_VERTEX_INDEXED</b></p>
<p>The current complexity value has no effect on the rendering of indexed line sets.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoIndexedLineSet</b><b>()</b> <br/> <br/> Creates an indexed line set node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws lines based on the current coordinates, normals, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks lines based on the current coordinates and transformation. Details about the intersection are returned in an <b>SoLineDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all vertices of the line set with the current transformation applied to them. Sets the center to the average of the coordinates of all vertices.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any line segment callbacks are registered with the action, they will be invoked for each successive segment in the line set.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>IndexedLineSet {</b>
vertexProperty	NULL
coordIndex	0
materialIndex	-1
normalIndex	-1
textureCoordIndex	-1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCoordinate3, SoDrawStyle, SoLineDetail, SoLineSet, SoVertexProperty</b></p>
