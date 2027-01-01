---
title: "SoLight(3)"
name: "solight"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solight/"
description: "SoLight – abstract base class for all light source nodes"
---

<p>SoLight – abstract base class for all light source nodes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoLight</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoLight.h&gt;</code></pre><p>Fields from class SoLight:</p><p>SoSFBool on SoSFFloat intensity SoSFColor color</p><p>Methods from class SoLight:</p><pre><code>static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p><b>SoLight</b> is the abstract base class for all light nodes. A light node defines an illumination source that may affect subsequent shapes in the scene graph, depending on the current lighting style. Light sources are affected by the current transformation. A light node under a separator does not affect any objects outside that separator.</p>
<p>You can also use a node kit to create a light; see the reference page for <b>SoLightKit</b>.</p> <h2>FIELDS</h2><p><b>SoSFBool	</b><b></b><b>on</b> <br/> <br/> Determines whether the source is active or inactive. When inactive, the source does not illuminate at all.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>intensity</b> <br/> <br/> Illumination intensity of light source. Valid values range from 0.0 (no illumination) to 1.0 (maximum illumination).</p>
<p> <br/> <br/> <b>SoSFColor	</b><b></b><b>color</b> <br/> <br/> Light source illumination color.</p>
 <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Activates this light (if so specified) during traversal. All shape nodes that come after this light in the scene graph are illuminated by this light.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<p>This is an abstract class. See the reference page of a derived class for the format and default values.</p> <h2>SEE ALSO</h2>
<p><b>SoDirectionalLight, SoEnvironment, SoLightKit, SoLightModel, SoMaterial, SoPointLight, SoSpotLight</b></p>
