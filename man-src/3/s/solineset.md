---
title: "SoLineSet(3)"
name: "solineset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solineset/"
description: "SoLineSet – polyline shape node"
---

<p>SoLineSet – polyline shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape &gt; SoNonIndexedShape &gt; SoLineSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoLineSet.h&gt;</code></pre><p>Fields from class SoLineSet:</p><p>SoMFInt32 numVertices</p><p>Fields from class SoNonIndexedShape:</p><p>SoSFInt32 startIndex</p><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoLineSet:</p><pre><code>SoLineSet()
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
<p><b>SoLineSet</b> uses the coordinates in order, starting with the first one. Each line has a number of vertices specified by a value in the <b>numVertices</b> field. For example, an <b>SoLineSet</b> with a <b>numVertices</b> of [3,4,2] would use coordinates 1, 2, and 3 for the first line, coordinates 4, 5, 6, and 7 for the second line, and coordinates 8 and 9 for the third.</p>
<p>The number of values in the <b>numVertices</b> field indicates the number of polylines in the set.</p>
<p>The coordinates of the line set are transformed by the current cumulative transformation. The lines are drawn with the current light model and drawing style (drawing style <b>FILLED</b> is treated as <b>LINES</b>).</p>
<p>Treatment of the current material and normal binding is as follows: The <b>PER_PART</b> binding specifies a material or normal for each segment of the line. The <b>PER_FACE</b> binding specifies a material or normal for each polyline. The <b>_INDEXED</b> bindings are equivalent to their non-indexed counterparts. The default material binding is <b>OVERALL</b>. The default normal binding is <b>PER_VERTEX</b>.</p>
<p>The current complexity value has no effect on the rendering of line sets.</p> <h2>FIELDS</h2><p><b>SoMFInt32	</b><b></b><b>numVertices</b> <br/> <br/> Number of vertices per polyline.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoLineSet</b><b>()</b> <br/> <br/> Creates a line set node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws lines based on the current coordinates, normals, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks lines based on the current coordinates and transformation. Details about the intersection are returned in an <b>SoLineDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all vertices of the line set with the current transformation applied to them. Sets the center to the average of the coordinates of all vertices.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any line segment callbacks are registered with the action, they will be invoked for each successive segment in the line set.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>LineSet {</b>
vertexProperty	NULL
startIndex	0
numVertices	-1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCoordinate3, SoDrawStyle, SoIndexedLineSet, SoLineDetail, SoVertexProperty</b></p>
