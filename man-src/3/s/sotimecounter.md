---
title: "SoTimeCounter(3)"
name: "sotimecounter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotimecounter/"
description: "SoTimeCounter – timed integer counter"
---

<p>SoTimeCounter – timed integer counter</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoTimeCounter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoTimeCounter.h&gt;</code></pre><p>Inputs from class SoTimeCounter:</p><p>SoSFTime timeIn SoSFShort min SoSFShort max SoSFShort step SoSFBool on SoSFFloat frequency SoMFFloat duty SoSFShort reset SoSFTrigger syncIn</p><p>Outputs from class SoTimeCounter:</p><p>(SoSFShort) output (SoSFTrigger) syncOut</p><p>Methods from class SoTimeCounter:</p><pre><code>SoTimeCounter()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine is a counter that outputs numbers, starting at a minimum value, increasing by a step value, and ending with a number that does not exceed the maximum value. When the maximum number is reached, it starts counting from the beginning again.</p>
<p>The difference between this engine and the <b>SoCounter</b> engine, is that this engine also has a <b>timeIn</b> input, which allows the counting cycles to be timed. This engine counts automatically over time; it does not need to be triggered to go to the next step. By default, the <b>timeIn</b> input is connected to the <b>realTime</b> global field. It can, however, be connected to any time source.</p>
<p>The <b>frequency</b> input field controls how many min-to-max cycles are performed per second. For example, a <b>frequency</b> value of 0.5 means that it will take 2 seconds to complete a single min-to-max cycle.</p>
<p>The steps in the count cycle do not necessarily all have the same duration. Using the <b>duty</b> input field, you can arbitrarily split the time period of the count cycle between the steps. For example, if there are 5 steps in the cycle, a duty input of (1., 2., 2., 2., 1.) will make the second, third, and fourth steps take twice as long as the first and last steps.</p>
<p>At any time the counter can be reset to a specific value. If you set the <b>reset</b> input field to a value, the engine will continue counting from there. Note that the counter will always output numbers based on the <b>min</b>, <b>max</b> and <b>step</b> values, and setting the <b>reset</b> value does not affect the those input fields. If the reset value is not a legal counter value, the counter will still behave as though it is:</p>
<pre>If <b>reset</b> is greater than <b>max</b>, the counter is set to <b>max</b>.
If <b>reset</b> is less than <b>min</b>, the counter is set to <b>min</b>.
If <b>reset</b> is between step values, the counter is set to the lower step.
</pre><p><br/>
Each time a counting cycle is started, the <b>syncOut</b> output is triggered. This output can be used to synchronize some other event with the counting cycle. Other events can also synchronize the counter by triggering the <b>syncIn</b> input.</p><p>You can pause the engine, by setting the <b>on</b> input to FALSE, and it will stop updating the output field. When you turn off the pause, by setting <b>on</b> to TRUE, it will start counting again from where it left off.</p> <h2>INPUTS</h2><p><b>SoSFTime	</b><b></b><b>timeIn</b> <br/> <br/> Running time.</p>
<p> <br/> <br/> <b>SoSFShort	</b><b></b><b>min</b> <br/> <br/> Minimum value for the counter.</p>
<p> <br/> <br/> <b>SoSFShort	</b><b></b><b>max</b> <br/> <br/> Maximum value for the counter.</p>
<p> <br/> <br/> <b>SoSFShort	</b><b></b><b>step</b> <br/> <br/> Counter step value.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>on</b> <br/> <br/> Counter pauses if this is set to FALSE.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>frequency</b> <br/> <br/> Number of <b>min</b>-to-<b>max</b> cycles per second.</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>duty</b> <br/> <br/> Duty cycle values.</p>
<p> <br/> <br/> <b>SoSFShort	</b><b></b><b>reset</b> <br/> <br/> Reset the counter to the specified value.</p>
<p> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>syncIn</b> <br/> <br/> Restart at the beginning of the cycle.</p>
 <h2>OUTPUTS</h2><p><b>(SoSFShort)	</b><b></b><b>output</b><b></b> <br/> <br/> Counts <b>min</b>-to-<b>max</b>, in <b>step</b> increments.</p>
<p> <br/> <br/> <b>(SoSFTrigger)	</b><b></b><b>syncOut</b><b></b> <br/> <br/> Triggers at cycle start.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTimeCounter</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TimeCounter {</b>
min	0
max	1
step	1
on	TRUE
frequency	1
duty	1
timeIn	&lt;current time&gt;
syncIn	
reset	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCounter, SoElapsedTime, SoEngineOutput</b></p>
