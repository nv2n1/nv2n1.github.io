---
title: "SoInterpolate(3)"
name: "sointerpolate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sointerpolate/"
description: "SoInterpolate – base class for all interpolator engines"
---

<p>SoInterpolate – base class for all interpolator engines</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoInterpolate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoInterpolate.h&gt;</code></pre><p>Inputs from class SoInterpolate:</p><p>SoSFFloat alpha</p><p>Outputs from class SoInterpolate:</p><p>(SoMFFloat) output</p><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p><b>SoInterpolate</b> is the abstract base class for all interpolator engines. An interpolator engine linearly interpolates between two values, based on the <b>alpha</b> input value. The <b>alpha</b> value should be between 0.0 and 1.0. The interpolator engines derived from this class define the input fields that are to be interpolated.</p> <h2>INPUTS</h2><p><b>SoSFFloat	</b><b></b><b>alpha</b> <br/> <br/> Interpolation control value.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFFloat)	</b><b></b><b>output</b><b></b> <br/> <br/> Interpolated value. The type of the output value is the same as the type of the input values, which is specified by the derived classes.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<p>This is an abstract class. See the reference page of a derived class for the format and default values.</p> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput, SoInterpolateFloat, SoInterpolateRotation, SoInterpolateVec2f, SoInterpolateVec3f, SoInterpolateVec4f</b></p>
