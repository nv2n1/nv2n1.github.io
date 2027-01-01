---
title: "SoGate(3)"
name: "sogate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sogate/"
description: "SoGate – selectively copies its input to its output"
---

<p>SoGate – selectively copies its input to its output</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoGate</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoGate.h&gt;</code></pre><p>Inputs from class SoGate:</p><p>SoSFBool enable SoSFTrigger trigger &lt;inputType&gt; input</p><p>Outputs from class SoGate:</p><p>(&lt;outputType&gt;) output</p><p>Methods from class SoGate:</p><pre><code>SoGate(SoType inputType)</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine selectively copies its input to its output. The type of the input field can be any subclass of <b>SoMField</b>. The type is specified when an instance of the class is created. For example, <b>SoGate(SoMFFloat::getClassTypeId())</b> creates an engine that copies floating-point values.</p>
<p>The <b>enable</b> input controls continous flow-through of values. While <b>enable</b> is TRUE, the input will be copied to the output. Alternatively, by touching the <b>trigger</b> input, you can copy a single value from the input to the output.</p>
<p>Note that unlike most other engine fields, <b>input</b> and <b>output</b> are pointers. Note also that by default <b>input</b> does not contain any values.</p> <h2>INPUTS</h2><p><b>SoSFBool	</b><b></b><b>enable</b> <br/> <br/> Enable continous flow-through.</p>
<p> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>trigger</b> <br/> <br/> Copy a single value.</p>
<p> <br/> <br/> <b>&lt;inputType&gt;	</b><b></b><b>input</b> <br/> <br/> The value that is copied to the output when the gate is open.</p>
 <h2>OUTPUTS</h2><p><b>(&lt;outputType&gt;)	</b><b></b><b>output</b><b></b> <br/> <br/> Contains a copy of the input value if the gate is open.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoGate</b><b>(SoType inputType)</b> <br/> <br/> Constructor. The argument specifies the type of the input field.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Gate {</b>
type	&lt;inputType&gt;
input	[]
enable	FALSE
trigger	
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput, SoConcatenate, SoSelectOne</b></p>
