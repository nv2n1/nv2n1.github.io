---
title: "SoOneShot(3)"
name: "sooneshot"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sooneshot/"
description: "SoOneShot – timer that runs for a pre-set amount of time"
---

<p>SoOneShot – timer that runs for a pre-set amount of time</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoOneShot</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoOneShot.h&gt;</code></pre><p>enum Flags { SoOneShot::RETRIGGERABLE Can start over during the cycle SoOneShot::HOLD_FINAL Output values stay high after cycle }</p><p>Inputs from class SoOneShot:</p><p>SoSFTime timeIn SoSFTime duration SoSFTrigger trigger SoSFBitMask flags SoSFBool disable</p><p>Outputs from class SoOneShot:</p><p>(SoSFTime) timeOut (SoSFBool) isActive (SoSFFloat) ramp</p><p>Methods from class SoOneShot:</p><pre><code>SoOneShot()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine is a timer that runs for a pre-set amount of time and then stops. By default, the <b>timeIn</b> input is connected to the <b>realTime</b> global field. It can, however, by connected to any other time source.</p>
<p>The timer is started when the <b>trigger</b> input is touched. It then runs for the specified <b>duration</b>, and updates the <b>timeOut</b> output with the time that has elapsed. During that time, the <b>ramp</b> output is also updated. The <b>ramp</b> output starts at 0.0 at the beginning of the cycle, and linearly increases until it reaches 1.0 at the end of the cycle.</p>
<p>You can disable the timer by setting the <b>disable</b> input to TRUE. The output value remains 0.0 while the timer is disabled. If the timer is disabled in the middle of a cycle the output values will be set to 0.0.</p>
<p>The <b>flags</b> input contains control flags. Using the flags you can set the timer to be retriggerable in the middle of a cycle, and set the output values to stay high after the cycle has been completed. By default, these flags are not set.</p> <h2>INPUTS</h2><p><b>SoSFTime	</b><b></b><b>timeIn</b> <br/> <br/> Running time.</p>
<p> <br/> <br/> <b>SoSFTime	</b><b></b><b>duration</b> <br/> <br/> Duration of the active cycle.</p>
<p> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>trigger</b> <br/> <br/> Start the cycle. The trigger will be ignored if it is touched in the middle of a cycle and the RETRIGGERABLE flag is not set.</p>
<p> <br/> <br/> <b>SoSFBitMask	</b><b></b><b>flags</b> <br/> <br/> Control flags.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>disable</b> <br/> <br/> If TRUE, the timer is disabled.</p>
 <h2>OUTPUTS</h2><p><b>(SoSFTime)	</b><b></b><b>timeOut</b><b></b> <br/> <br/> Elapsed time from the start.</p>
<p> <br/> <br/> <b>(SoSFBool)	</b><b></b><b>isActive</b><b></b> <br/> <br/> Is TRUE during the active cycle.</p>
<p> <br/> <br/> <b>(SoSFFloat)	</b><b></b><b>ramp</b><b></b> <br/> <br/> Ramps linearly from 0.0 to 1.0.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoOneShot</b><b>()</b> <br/> <br/> Constructor</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>OneShot {</b>
duration	1
trigger	
flags	()
disable	FALSE
timeIn	&lt;current time&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoElapsedTime, SoEngineOutput</b></p>
