---
title: "SoClipPlane(3)"
name: "soclipplane"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soclipplane/"
description: "SoClipPlane – clipping plane node"
---

<p>SoClipPlane – clipping plane node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoClipPlane</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoClipPlane.h&gt;</code></pre><p>Fields from class SoClipPlane:</p><p>SoSFPlane plane SoSFBool on</p><p>Methods from class SoClipPlane:</p><pre><code>SoClipPlane()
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
<p>This node clips all subsequent shapes in the scene graph to the half-space defined by the <b>plane</b> field. The half-space is the side of the plane in the direction of the plane normal. For example, if the plane is positioned at the origin and the normal is pointing down the positive X axis, everything in the negative X space will be clipped away.</p>
<p>Any number of clipping planes may be active simultaneously, although the graphics library may place a limit on this number during rendering.</p> <h2>FIELDS</h2><p><b>SoSFPlane	</b><b></b><b>plane</b> <br/> <br/> Plane defining half-space.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>on</b> <br/> <br/> Whether clipping plane is active.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoClipPlane</b><b>()</b> <br/> <br/> Creates a clip plane node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoRayPickAction</b> <br/> <br/> Adds the plane to the current list of clipping planes in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ClipPlane {</b>
plane	1 0 0  0
on	TRUE
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCamera, SoShapeHints</b></p>
