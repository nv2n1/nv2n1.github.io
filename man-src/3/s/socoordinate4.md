---
title: "SoCoordinate4(3)"
name: "socoordinate4"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socoordinate4/"
description: "SoCoordinate4 – rational coordinate point node"
---

<p>SoCoordinate4 – rational coordinate point node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoCoordinate4</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoCoordinate4.h&gt;</code></pre><p>Fields from class SoCoordinate4:</p><p>SoMFVec4f point</p><p>Methods from class SoCoordinate4:</p><pre><code>SoCoordinate4()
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
<p>This node defines a set of 3D coordinates to be used by subsequent vertex-based shape nodes (those derived from <b>SoVertexShape</b>) or shape nodes that use them as control points (such as NURBS curves and surfaces). Coordinates are specifed as rational 4-vectors; the corresponding 3D point is computed by dividing the first three components by the fourth. This node does not produce a visible result during rendering; it simply replaces the current coordinates in the rendering state for subsequent nodes to use.</p>
<p>This node exists primarily for use with NURBS curves and surfaces. However, it can be used to define coordinates for any vertex-based shape.</p> <h2>FIELDS</h2><p><b>SoMFVec4f	</b><b></b><b>point</b> <br/> <br/> Coordinate point(s).</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoCoordinate4</b><b>()</b> <br/> <br/> Creates a coordinate node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Sets coordinates in current traversal state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Coordinate4 {</b>
point	0 0 0 1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCoordinate4, SoIndexedNurbsCurve, SoIndexedNurbsSurface, SoNurbsCurve, SoNurbsProfile, SoNurbsSurface, SoVertexShape</b></p>
