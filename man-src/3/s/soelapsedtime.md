---
title: "SoElapsedTime(3)"
name: "soelapsedtime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soelapsedtime/"
description: "SoElapsedTime – basic controllable time source"
---

<p>SoElapsedTime – basic controllable time source</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoElapsedTime</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoElapsedTime.h&gt;</code></pre><p>Inputs from class SoElapsedTime:</p><p>SoSFTime timeIn SoSFFloat speed SoSFBool on SoSFBool pause SoSFTrigger reset</p><p>Outputs from class SoElapsedTime:</p><p>(SoSFTime) timeOut</p><p>Methods from class SoElapsedTime:</p><pre><code>SoElapsedTime()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine functions as a stopwatch; it outputs the time that has elapsed since it started running. By default, the <b>timeIn</b> input is connected to the <b>realTime</b> global field. It can, however, be connected to any other time source.</p>
<p>The ouput from the engine is the time that has elapsed since it started running, or since the <b>reset</b> input was last triggered. You can affect the speed of the output time by setting the <b>speed</b> scale factor. A value greater than 1.0 will speed up the output, and a value less than 1.0 will slow it down.</p>
<p>If you pause the engine, by setting the <b>pause</b> input to TRUE, it stops updating the <b>timeOut</b> output. When you turn off the pause, it jumps to its current position without losing time. Alternatively, if you want to stop the engine for a while, and then restart it from where it left off, use the <b>on</b> input field.</p> <h2>INPUTS</h2><p><b>SoSFTime	</b><b></b><b>timeIn</b> <br/> <br/> Running time.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>speed</b> <br/> <br/> Scale factor for time.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>on</b> <br/> <br/> TRUE to start running, FALSE to stop.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>pause</b> <br/> <br/> TRUE to freeze, FALSE to continue running.</p>
<p> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>reset</b> <br/> <br/> Reset the base time.</p>
 <h2>OUTPUTS</h2><p><b>(SoSFTime)	</b><b></b><b>timeOut</b><b></b> <br/> <br/> Time elapsed, modified by the speed factor.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoElapsedTime</b><b>()</b> <br/> <br/> Constructor.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ElapsedTime {</b>
timeIn	&lt;current time&gt;
speed	1
on	TRUE
pause	FALSE
reset	
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTimeCounter, SoOneShot, SoEngineOutput</b></p>
