---
title: "SoConcatenate(3)"
name: "soconcatenate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soconcatenate/"
description: "SoConcatenate – joins separate fields into a single multiple-value field"
---

<p>SoConcatenate – joins separate fields into a single multiple-value field</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoConcatenate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoConcatenate.h&gt;</code></pre><p>Inputs from class SoConcatenate:</p><p>&lt;inputType&gt; input[10]</p><p>Outputs from class SoConcatenate:</p><p>(&lt;outputType&gt;) output</p><p>Methods from class SoConcatenate:</p><pre><code>SoConcatenate(SoType inputType)</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine joins up to 10 separate fields of a type into a single multiple-valued field of the same type. The type of the input fields can be any subclass of <b>SoMField</b> The type is specified when an instance of the class is created. For example, <b>SoConcatenate(SoMFFloat::getClassTypeId())</b> creates an engine that concatenates floating-point values.</p>
<p>The <b>input</b> field is a 10-element array, where each element can be connected to single- or multiple-valued fields. All the values in the input are concatenated together to form one multiple-value field. For example, if <b>input[0]</b> contains 10 values and <b>input[1]</b> contains 3 values, the output will contain 13 values.</p>
<p>Note that, unlike the output of most engines, <b>output</b> is a pointer. Note also that by default <b>input</b> does not contain any values, and no value is output from the engine.</p> <h2>INPUTS</h2><p><b>&lt;inputType&gt;	</b><b></b><b>input[10]</b></p>
 <h2>OUTPUTS</h2><p><b>(&lt;outputType&gt;)	</b><b></b><b>output</b><b></b></p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoConcatenate</b><b>(SoType inputType)</b> <br/> <br/> Constructor. The argument specifies the type of values to concatenate.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Concatenate {</b>
type	&lt;inputType&gt;
input0	[]
input1	[]
input2	[]
input3	[]
input4	[]
input5	[]
input6	[]
input7	[]
input8	[]
input9	[]
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput, SoGate, SoSelectOne</b></p>
