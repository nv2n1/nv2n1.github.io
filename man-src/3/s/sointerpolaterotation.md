---
title: "SoInterpolateRotation(3)"
name: "sointerpolaterotation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sointerpolaterotation/"
description: "SoInterpolateRotation – interpolates rotation values"
---

<p>SoInterpolateRotation – interpolates rotation values</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoInterpolate &gt; SoInterpolateRotation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoInterpolate.h&gt;</code></pre><p>Inputs from class SoInterpolateRotation:</p><p>SoMFRotation input0 SoMFRotation input1</p><p>Inputs from class SoInterpolate:</p><p>SoSFFloat alpha</p><p>Outputs from class SoInterpolate:</p><p>(SoMFRotation) output</p><p>Methods from class SoInterpolateRotation:</p><pre><code>SoInterpolateRotation()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine linearly interpolates between two rotation values, based on the <b>alpha</b> input value. The <b>alpha</b> value should be between 0.0 and 1.0.</p>
<p>The input fields can have multiple rotations, allowing the engine to interpolate several objects in parallel. One of the inputs may have more values than the other. In that case, the last value of the shorter input will be repeated as necessary.</p> <h2>INPUTS</h2><p><b>SoMFRotation	</b><b></b><b>input0</b> <br/> <br/> <b>SoMFRotation	</b><b></b><b>input1</b> <br/> <br/> The engine linearly interpolates from <b>input0</b> to <b>input1</b>.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoInterpolateRotation</b><b>()</b> <br/> <br/> Constructor.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>InterpolateRotation {</b>
alpha	0
input0	0 0 1  0
input1	0 0 1  0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput, SoInterpolateFloat, SoInterpolateVec2f, SoInterpolateVec3f, SoInterpolateVec4f</b></p>
