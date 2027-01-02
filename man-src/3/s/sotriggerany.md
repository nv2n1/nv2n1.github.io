---
title: "SoTriggerAny(3)"
name: "sotriggerany"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotriggerany/"
description: "SoTriggerAny – provides fan-in for triggers"
---

<p>SoTriggerAny – provides fan-in for triggers</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoTriggerAny</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoSoTriggerAny.h&gt;</code></pre><p>Inputs from class SoTriggerAny:</p><p>SoSFTrigger input0 SoSFTrigger input1 SoSFTrigger input2 SoSFTrigger input3 SoSFTrigger input4 SoSFTrigger input5 SoSFTrigger input6 SoSFTrigger input7 SoSFTrigger input8 SoSFTrigger input9</p><p>Outputs from class SoTriggerAny:</p><p>(SoSFTrigger) output</p><p>Methods from class SoTriggerAny:</p><pre><code>SoTriggerAny()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine takes up to 10 input triggers, and produces one trigger output. The output is triggered whenever one of the inputs is touched.</p> <h2>INPUTS</h2><p><b>SoSFTrigger	</b><b></b><b>input0</b> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>input1</b> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>input2</b> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>input3</b> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>input4</b> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>input5</b> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>input6</b> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>input7</b> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>input8</b> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>input9</b></p>
 <h2>OUTPUTS</h2><p><b>(SoSFTrigger)	</b><b></b><b>output</b><b></b> <br/> <br/> Triggered when any of the inputs is touched.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTriggerAny</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TriggerAny {</b>
input0	
input1	
input2	
input3	
input4	
input5	
input6	
input7	
input8	
input9	
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput, SoSFTrigger</b></p>
