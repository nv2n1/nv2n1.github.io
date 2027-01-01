---
title: "SoBoolOperation(3)"
name: "sobooloperation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sobooloperation/"
description: "SoBoolOperation – performs Boolean operations"
---

<p>SoBoolOperation – performs Boolean operations</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoBoolOperation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoBoolOperation.h&gt;</code></pre><p>enum Operation { SoBoolOperation::CLEAR SoBoolOperation::SET SoBoolOperation::A SoBoolOperation::NOT_A SoBoolOperation::B SoBoolOperation::NOT_B SoBoolOperation::A_OR_B SoBoolOperation::NOT_A_OR_B SoBoolOperation::A_OR_NOT_B SoBoolOperation::NOT_A_OR_NOT_B SoBoolOperation::A_AND_B SoBoolOperation::NOT_A_AND_B SoBoolOperation::A_AND_NOT_B SoBoolOperation::NOT_A_AND_NOT_B SoBoolOperation::A_EQUALS_B SoBoolOperation::A_NOT_EQUALS_B }</p><p>Inputs from class SoBoolOperation:</p><p>SoMFBool a SoMFBool b SoMFEnum operation</p><p>Outputs from class SoBoolOperation:</p><p>(SoMFBool) output (SoMFBool) inverse</p><p>Methods from class SoBoolOperation:</p><pre><code>SoBoolOperation()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine performs a Boolean operation on two inputs, and returns both the result of the operation and its inverse.</p>
<p>The input fields can have multiple values, allowing the engine to perform several Boolean operations in parallel. One input may have more values than the other. In that case, the last value of the shorter input will be repeated as necessary.</p> <h2>INPUTS</h2><p><b>SoMFBool	</b><b></b><b>a</b> <br/> <br/> First argument to the Boolean operation.</p>
<p> <br/> <br/> <b>SoMFBool	</b><b></b><b>b</b> <br/> <br/> Second argument to the Boolean operation.</p>
<p> <br/> <br/> <b>SoMFEnum	</b><b></b><b>operation</b> <br/> <br/> The Boolean operation.</p>
 <h2>OUTPUTS</h2><p><b>(SoMFBool)	</b><b></b><b>output</b><b></b> <br/> <br/> Result of the Boolean operation applied to the inputs.</p>
<p> <br/> <br/> <b>(SoMFBool)	</b><b></b><b>inverse</b><b></b> <br/> <br/> Inverse of <b>output</b>.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoBoolOperation</b><b>()</b> <br/> <br/> Constructor.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>BoolOperation {</b>
a	FALSE
b	FALSE
operation	A
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput, SoCalculator</b></p>
