---
title: "SoSpotLight(3)"
name: "sospotlight"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sospotlight/"
description: "SoSpotLight – node representing a spotlight source"
---

<p>SoSpotLight – node representing a spotlight source</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoLight &gt; SoSpotLight</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoSpotLight.h&gt;</code></pre><p>Fields from class SoSpotLight:</p><p>SoSFVec3f location SoSFVec3f direction SoSFFloat dropOffRate SoSFFloat cutOffAngle</p><p>Fields from class SoLight:</p><p>SoSFBool on SoSFFloat intensity SoSFColor color</p><p>Methods from class SoSpotLight:</p><pre><code>SoSpotLight()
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
<p>This node defines a spotlight style light source. A spotlight is placed at a fixed location in 3-space and illuminates in a cone along a particular direction. The intensity of the illumination drops off exponentially as a ray of light diverges from this direction toward the edges of the cone. The rate of drop-off and the angle of the cone are controlled by the <b>dropOffRate</b> and <b>cutOffAngle</b> fields.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>location</b> <br/> <br/> Location of the source.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>direction</b> <br/> <br/> Principal direction of illumination (center axis of cone).</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>dropOffRate</b> <br/> <br/> Rate of intensity drop-off per change in angle from primary direction: 0 = constant intensity, 1 = very sharp drop-off</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>cutOffAngle</b> <br/> <br/> Angle (in radians) outside of which intensity is zero, measured from the center axis of the cone to an edge.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSpotLight</b><b>()</b> <br/> <br/> Creates a spotlight source node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Activates this light (if so specified) during traversal. All shape nodes that come after this light in the scene graph are illuminated by this light. The light's location is affected by the current transformation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>SpotLight {</b>
on	TRUE
intensity	1
color	1 1 1
location	0 0 1
direction	0 0 -1
dropOffRate	0
cutOffAngle	0.785398
}</pre> <h2>SEE ALSO</h2>
<p><b>SoDirectionalLight, SoPointLight</b></p>
