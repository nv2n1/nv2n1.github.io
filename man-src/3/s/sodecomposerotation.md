---
title: "SoDecomposeRotation(3)"
name: "sodecomposerotation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodecomposerotation/"
description: "SoDecomposeRotation – decomposes rotation values"
---

<p>SoDecomposeRotation – decomposes rotation values</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoDecomposeRotation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoCompose.h&gt;</code></pre><p>Inputs from class SoDecomposeRotation:</p><p>SoMFRotation rotation</p><p>Outputs from class SoDecomposeRotation:</p><p>(SoMFVec3f) axis (SoMFFloat) angle</p><p>Methods from class SoDecomposeRotation:</p><pre><code>SoDecomposeRotation()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine takes as input a rotation, and decomposes it into an axis value and a rotation angle (in radians).</p>
<p>The input can have multiple values, allowing the engine to decompose several rotations in parallel.</p> <h2>INPUTS</h2><p><b>SoMFRotation	</b><b></b><b>rotation</b> <br/> <br/> Rotation to be decomposed.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFVec3f)	</b><b></b><b>axis</b><b></b> <br/> <br/> Axis of rotation derived from the input.</p>
<p> <br/> <br/> <b>(SoMFFloat)	</b><b></b><b>angle</b><b></b> <br/> <br/> Angle (in radians) derived from the input.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoDecomposeRotation</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>DecomposeRotation {</b>
rotation	0 0 1  0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoDecomposeRotationFromTo, SoComposeRotation, SoEngineOutput</b></p>
