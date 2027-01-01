---
title: "SoLightModel(3)"
name: "solightmodel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solightmodel/"
description: "SoLightModel – node that defines the lighting model to use when rendering"
---

<p>SoLightModel – node that defines the lighting model to use when rendering</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoLightModel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoLightModel.h&gt;</code></pre><p>enum Model { SoLightModel::BASE_COLOR Use only the base (diffuse) object color SoLightModel::PHONG Use Phong lighting model }</p><p>Fields from class SoLightModel:</p><p>SoSFEnum model</p><p>Methods from class SoLightModel:</p><pre><code>SoLightModel()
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
<p>This node defines the lighting model to be used when rendering subsequent shapes. The lighting model is specified in the <b>model</b> field. When the default model (Phong lighting) is used, light sources are required in a scene for objects to be easily visible.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>model</b> <br/> <br/> Lighting model to use</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoLightModel</b><b>()</b> <br/> <br/> Creates a light model node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Sets the current lighting model in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>LightModel {</b>
model	PHONG
}</pre> <h2>SEE ALSO</h2>
<p><b>SoBaseColor, SoEnvironment, SoLight, SoMaterial</b></p>
