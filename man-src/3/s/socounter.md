---
title: "SoCounter(3)"
name: "socounter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socounter/"
description: "SoCounter – triggered integer counter"
---

<p>SoCounter – triggered integer counter</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoCounter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoCounter.h&gt;</code></pre><p>Inputs from class SoCounter:</p><p>SoSFShort min SoSFShort max SoSFShort step SoSFTrigger trigger SoSFShort reset</p><p>Outputs from class SoCounter:</p><p>(SoSFShort) output (SoSFTrigger) syncOut</p><p>Methods from class SoCounter:</p><pre><code>SoCounter()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine is a counter that outputs numbers, starting at a minimum value, increasing by a step value, and ending with a number that does not exceed the maximum value. It outputs the next number whenever the <b>trigger</b> input is touched. When the maximum number is reached, it starts counting from the beginning again.</p>
<p>At any time the counter can be reset to a specific value by setting the <b>reset</b> input field to that value. The next time the counter is triggered it will start counting from there. Note that the counter will always output numbers based on the min, max and step values, and setting the reset value does not affect those input fields. If the reset value is not a legal counter value, the counter will still behave as though it is.</p>
<pre>If <b>reset</b> is greater than <b>max</b>, the counter is set to <b>max</b>.
If <b>reset</b> is less than <b>min</b>, the counter is set to <b>min</b>.
If <b>reset</b> is between steps, the counter is set to the lower step value.
</pre>
<p>Each time a counting cycle is started, the <b>syncOut</b> output is triggered. This output can be used to synchronize some other event with the counting cycle.</p> <h2>INPUTS</h2><p><b>SoSFShort	</b><b></b><b>min</b> <br/> <br/> Minimum value for the counter.</p>
<p> <br/> <br/> <b>SoSFShort	</b><b></b><b>max</b> <br/> <br/> Maximum value for the counter.</p>
<p> <br/> <br/> <b>SoSFShort	</b><b></b><b>step</b> <br/> <br/> Counter step value.</p>
<p> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>trigger</b> <br/> <br/> Go to the next step.</p>
<p> <br/> <br/> <b>SoSFShort	</b><b></b><b>reset</b> <br/> <br/> At the next trigger, reset the counter to the specified value.</p>
 <h2>OUTPUTS</h2><p><b>(SoSFShort)	</b><b></b><b>output</b><b></b> <br/> <br/> Counts min-to-max in step increments.</p>
<p> <br/> <br/> <b>(SoSFTrigger)	</b><b></b><b>syncOut</b><b></b> <br/> <br/> Triggers at cycle start.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoCounter</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Counter {</b>
min	0
max	1
step	1
trigger	
reset	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTimeCounter, SoEngineOutput</b></p>
