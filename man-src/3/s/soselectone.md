---
title: "SoSelectOne(3)"
name: "soselectone"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soselectone/"
description: "SoSelectOne – selects one value from a multiple-value field."
---

<p>SoSelectOne – selects one value from a multiple-value field.</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoSelectOne</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoSelectOne.h&gt;</code></pre><p>Inputs from class SoSelectOne:</p><p>SoSFInt32 index &lt;inputType&gt; input</p><p>Outputs from class SoSelectOne:</p><p>(&lt;outputType&gt;) output</p><p>Methods from class SoSelectOne:</p><pre><code>SoSelectOne(SoType inputType)</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine selects a single value from a multiple-value field, based on the input field <b>index</b>. The type of the input field can be any subclass of <b>SoMField</b>, and the type of the output is the corresponding subclass of <b>SoSField</b>. For example, if the input type is <b>SoMFVec3f</b>, the output type will be <b>SoSFVec3f</b>. The type is specified when an instance of the class is created. For example, <b>SoSelectOne(SoMFFloat::getClassTypeId())</b> creates an engine that selects one floating-point value.</p>
<p>Note that unlike most other engine fields, the <b>input</b> field and <b>output</b> are pointers. Note also that by default <b>input</b> does not contain any values, and no value is output from the engine.</p> <h2>INPUTS</h2><p><b>SoSFInt32	</b><b></b><b>index</b> <br/> <br/> Index of the value to select from the multiple-value field.</p>
<p> <br/> <br/> <b>&lt;inputType&gt;	</b><b></b><b>input</b> <br/> <br/> The multiple-value field from which the value will be selected.</p>
 <h2>OUTPUTS</h2><p><b>(&lt;outputType&gt;)	</b><b></b><b>output</b><b></b> <br/> <br/> The single value selected.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSelectOne</b><b>(SoType inputType)</b> <br/> <br/> Constructor. The argument specifies the type of the multiple-value input field.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>SelectOne {</b>
type	&lt;inputType&gt;
input	[]
index	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput, SoConcatenate, SoGate</b></p>
