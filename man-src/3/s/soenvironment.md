---
title: "SoEnvironment(3)"
name: "soenvironment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soenvironment/"
description: "SoEnvironment – global environment node"
---

<p>SoEnvironment – global environment node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoEnvironment</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoEnvironment.h&gt;</code></pre><p>enum FogType { SoEnvironment::NONE No fog SoEnvironment::HAZE Linear increase in opacity with distance SoEnvironment::FOG Exponential increase in opacity SoEnvironment::SMOKE Exponential squared increase in opacity }</p><p>Fields from class SoEnvironment:</p><p>SoSFFloat ambientIntensity SoSFColor ambientColor SoSFVec3f attenuation SoSFEnum fogType SoSFColor fogColor SoSFFloat fogVisibility</p><p>Methods from class SoEnvironment:</p><pre><code>SoEnvironment()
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
<p>This node describes global environmental attributes such as ambient lighting, light attenuation, and fog.</p>
<p>Ambient lighting is the amount of extra light impinging on each surface point when the lighting model is Phong (see <b>SoLightModel</b>).</p>
<p>Light attenuation affects all subsequent lights in a scene (see <b>SoLight</b>). It is a quadratic function of distance from a light source to a surface point. The three coefficients are specified in the <b>attenuation</b> field. Attenuation works only for light sources with a fixed location, such as point and spot lights.</p>
<p>Fog has one of four types, each of which blends each surface point with the specified fog color. Each type interprets the <b>visibility</b> field to be the distance at which fog totally obscures objects. A <b>visibility</b> value of 0 (the default) causes the <b>SoEnvironment</b> node to set up fog so that the visibility is the distance to the far clipping plane of the current camera.</p>
<p>Note that this node has effect only during rendering, and that it does not inherit field values from other <b>SoEnvironment</b> nodes.</p> <h2>FIELDS</h2><p><b>SoSFFloat	</b><b></b><b>ambientIntensity</b> <br/> <br/> <b>SoSFColor	</b><b></b><b>ambientColor</b> <br/> <br/> Intensity and RGB color of ambient lighting (for Phong lighting).</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>attenuation</b> <br/> <br/> Squared, linear, and constant light attenuation coefficients (in that order) with respect to distance of light from surface (for Phong lighting).</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>fogType</b> <br/> <br/> <b>SoSFColor	</b><b></b><b>fogColor</b> <br/> <br/> <b>SoSFFloat	</b><b></b><b>fogVisibility</b> <br/> <br/> Type of fog, color of fog, and visibility distance, which is the distance at which fog totally obscures objects.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoEnvironment</b><b>()</b> <br/> <br/> Creates an environment node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Sets the current environment parameters to those specified with this node. Successive geometries will be rendered using this environment.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Environment {</b>
ambientIntensity	0.2
ambientColor	1 1 1
attenuation	0 0 1
fogType	NONE
fogColor	1 1 1
fogVisibility	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoLight, SoLightModel</b></p>
