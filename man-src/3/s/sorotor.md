---
title: "SoRotor(3)"
name: "sorotor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sorotor/"
description: "SoRotor – animated rotation node"
---

<p>SoRotor – animated rotation node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoRotation &gt; SoRotor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoRotor.h&gt;</code></pre><p>Fields from class SoRotor:</p><p>SoSFFloat speed SoSFBool on</p><p>Fields from class SoRotation:</p><p>SoSFRotation rotation</p><p>Methods from class SoRotor:</p><pre><code>SoRotor()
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
<p>The <b>SoRotor</b> class is derived from <b>SoRotation</b>, so it applies a rotation to the current transformation. Using engines connected to the <b>realTime</b> global field, the rotation value is animated over time, achieving a spinning effect. The period of the rotation can be adjusted by changing the <b>speed</b> field.</p>
<p>The current rotation at any time is available in the <b>rotation</b> field, inherited from <b>SoRotation</b>. This field can also be set to specify the axis of rotation. Note that unless a non-zero rotation is specified for the rotation, the node will not know which axis to use. For example, to set a rotor to spin about the y-axis, use the following:</p>
<pre><b></b>
<b>rotor-&gt;rotation.setValue(axis, 0.1);</b>
<b></b></pre><p><br/>
where <b>axis</b> is a vector containing (0,1,0). Any non-zero angle can be used in this code.</p><h2>FIELDS</h2><p><b>SoSFFloat	</b><b></b><b>speed</b> <br/> <br/> Defines the speed of the rotor, in revolutions per second.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>on</b> <br/> <br/> Allows applications to enable or disable the motion easily.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoRotor</b><b>()</b> <br/> <br/> Creates a rotor node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Concatenates current rotation value with the current transformation matrix.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns transformation matrix specified by the rotation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Rotor {</b>
rotation	0 0 1  0
speed	1
on	TRUE
}</pre> <h2>SEE ALSO</h2>
<p><b>SoPendulum, SoShuttle</b></p>
