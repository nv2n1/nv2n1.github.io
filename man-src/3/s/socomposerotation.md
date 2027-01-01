---
title: "SoComposeRotation(3)"
name: "socomposerotation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socomposerotation/"
description: "SoComposeRotation – composes a rotation from axis and angle values"
---

<p>SoComposeRotation – composes a rotation from axis and angle values</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoComposeRotation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoCompose.h&gt;</code></pre><p>Inputs from class SoComposeRotation:</p><p>SoMFVec3f axis SoMFFloat angle</p><p>Outputs from class SoComposeRotation:</p><p>(SoMFRotation) rotation</p><p>Methods from class SoComposeRotation:</p><pre><code>SoComposeRotation()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
virtual int getOutputs(SoEngineOutputList &amp;list) const
SoEngineOutput * getOutput(const SbName &amp;outputName) const
SbBool getOutputName(const SoEngineOutput *output, SbName &amp;outputName) const
SoEngine * copy() const
static SoEngine * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoEngineList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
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
<p>This engine has two inputs, representing an <b>axis</b> of rotation and a rotation <b>angle</b> in radians. As output, the engine composes the inputs into a rotation field.</p>
<p>The input fields can have multiple values, allowing the engine to compose several rotations in parallel. Some inputs may have more values than others. In such cases, the last value of the shorter inputs will be repeated as necessary.</p> <h2>INPUTS</h2><p><b>SoMFVec3f	</b><b></b><b>axis</b> <br/> <br/> Axis of rotation.</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>angle</b> <br/> <br/> Angle of rotation.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFRotation)	</b><b></b><b>rotation</b><b></b> <br/> <br/> Rotation field, defined by the inputs.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoComposeRotation</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ComposeRotation {</b>
axis	0 0 1
angle	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoComposeRotationFromTo, SoDecomposeRotation, SoEngineOutput</b></p>
