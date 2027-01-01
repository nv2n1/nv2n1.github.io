---
title: "SoPointSet(3)"
name: "sopointset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopointset/"
description: "SoPointSet – point set shape node"
---

<p>SoPointSet – point set shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoVertexShape &gt; SoNonIndexedShape &gt; SoPointSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoPointSet.h&gt;</code></pre><p>Fields from class SoPointSet:</p><p>SoSFInt32 numPoints</p><p>Fields from class SoNonIndexedShape:</p><p>SoSFInt32 startIndex</p><p>Fields from class SoVertexShape:</p><p>SoSFNode vertexProperty</p><p>Methods from class SoPointSet:</p><pre><code>SoPointSet()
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
<p>This node represents a set of points located at the coordinates specified by the <b>vertexProperty</b> field (from <b>SoVertexShape</b>) or the current inherited coordinates. For optimal performance, the <b>vertexProperty</b> field is recommended.</p>
<p><b>SoPointSet</b> uses the coordinates in order, starting with the first one. The number of points in the set is specified by the <b>numPoints</b> field.</p>
<p>The coordinates of the point set are transformed by the current cumulative transformation. The points are drawn with the current light model and drawing style (drawing styles <b>FILLED</b> and <b>LINES</b> are treated as <b>POINTS</b>).</p>
<p>Treatment of the current material and normal binding is as follows: <b>PER_PART</b>, <b>PER_FACE</b>, and <b>PER_VERTEX</b> bindings bind one material or normal to each point. The default material binding is <b>OVERALL</b>. The default normal binding is <b>PER_VERTEX</b>.</p> <h2>FIELDS</h2><p><b>SoSFInt32	</b><b></b><b>numPoints</b> <br/> <br/> Number of points.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoPointSet</b><b>()</b> <br/> <br/> Creates a point set node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws points based on the current coordinates, normals, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Picks points based on the current coordinates and transformation. Details about the intersection are returned in an <b>SoPointDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses all points in the set with the current transformation applied to them. Sets the center to the average of the coordinates of all points.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any point callbacks are registered with the action, they will be invoked for each point in the set.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>PointSet {</b>
vertexProperty	NULL
startIndex	0
numPoints	-1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCoordinate3, SoDrawStyle, SoPointDetail, SoVertexProperty</b></p>
