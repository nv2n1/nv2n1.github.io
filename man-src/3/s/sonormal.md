---
title: "SoNormal(3)"
name: "sonormal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonormal/"
description: "SoNormal – node that defines surface normals for shapes"
---

<p>SoNormal – node that defines surface normals for shapes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoNormal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoNormal.h&gt;</code></pre><p>Fields from class SoNormal:</p><p>SoMFVec3f vector</p><p>Methods from class SoNormal:</p><pre><code>SoNormal()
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
<p>This node defines a set of 3D surface normal vectors to be used by vertex-based shape nodes that follow it in the scene graph. This node does not produce a visible result during rendering; it simply replaces the current normals in the rendering state for subsequent nodes to use. This node contains one multiple-valued field that contains the normal vectors.</p>
<p>Surface normals are needed to compute lighting when the Phong lighting model is used. Most vertex-based shapes that use normals can compute default normals if none are specified, depending on the current normal binding.</p> <h2>FIELDS</h2><p><b>SoMFVec3f	</b><b></b><b>vector</b> <br/> <br/> Surface normal vectors.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoNormal</b><b>()</b> <br/> <br/> Creates a surface normal node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoRayPickAction</b> <br/> <br/> Sets the current normals in the traversal state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Normal {</b>
vector	[  ]
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCoordinate3, SoLightModel, SoNormalBinding, SoVertexShape</b></p>
