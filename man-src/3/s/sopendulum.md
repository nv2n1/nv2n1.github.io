---
title: "SoPendulum(3)"
name: "sopendulum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopendulum/"
description: "SoPendulum – animated oscillating rotation node"
---

<p>SoPendulum – animated oscillating rotation node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoRotation &gt; SoPendulum</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoPendulum.h&gt;</code></pre><p>Fields from class SoPendulum:</p><p>SoSFRotation rotation0 SoSFRotation rotation1 SoSFFloat speed SoSFBool on</p><p>Fields from class SoRotation:</p><p>SoSFRotation rotation</p><p>Methods from class SoPendulum:</p><pre><code>SoPendulum()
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
<p>The <b>SoPendulum</b> class is derived from <b>SoRotation</b>, so it applies a rotation to the current transformation. Using engines connected to the <b>realTime</b> global field, the rotation value is animated over time between two fixed rotations, achieving the effect of a swinging pendulum. The period of the swing can be adjusted by changing the <b>speed</b> field. The current rotation at any time is available in the <b>rotation</b> field, inherited from <b>SoRotation</b></p> <h2>FIELDS</h2><p><b>SoSFRotation	</b><b></b><b>rotation0</b> <br/> <br/> <b>SoSFRotation	</b><b></b><b>rotation1</b> <br/> <br/> These define the two fixed rotations that are interpolated to create the pendular motion.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>speed</b> <br/> <br/> Defines the speed of the pendulum, in cycles per second.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>on</b> <br/> <br/> Allows applications to enable or disable the motion easily.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoPendulum</b><b>()</b> <br/> <br/> Creates a pendulum node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Concatenates interpolated rotation value with the current transformation matrix.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns transformation matrix specified by the interpolated rotation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Pendulum {</b>
rotation	0 0 1  0
rotation0	0 0 1  0
rotation1	0 0 1  0
speed	1
on	TRUE
}</pre> <h2>SEE ALSO</h2>
<p><b>SoRotor, SoShuttle</b></p>
