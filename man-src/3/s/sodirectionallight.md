---
title: "SoDirectionalLight(3)"
name: "sodirectionallight"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodirectionallight/"
description: "SoDirectionalLight – node representing a directional light source"
---

<p>SoDirectionalLight – node representing a directional light source</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoLight &gt; SoDirectionalLight</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoDirectionalLight.h&gt;</code></pre><p>Fields from class SoDirectionalLight:</p><p>SoSFVec3f direction</p><p>Fields from class SoLight:</p><p>SoSFBool on SoSFFloat intensity SoSFColor color</p><p>Methods from class SoDirectionalLight:</p><pre><code>SoDirectionalLight()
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
<p>This node defines a directional light source that illuminates along rays parallel to a given 3-dimensional vector.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>direction</b> <br/> <br/> Illumination direction vector.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoDirectionalLight</b><b>()</b> <br/> <br/> Creates a directional light source node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Activates this light (if so specified) during traversal. All shape nodes that come after this light in the scene graph are illuminated by this light. The light's direction is affected by the current transformation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>DirectionalLight {</b>
on	TRUE
intensity	1
color	1 1 1
direction	0 0 -1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoPointLight, SoSpotLight</b></p>
