---
title: "SoOnOff(3)"
name: "soonoff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soonoff/"
description: "SoOnOff – engine that functions as an on/off switch"
---

<p>SoOnOff – engine that functions as an on/off switch</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoEngine &gt; SoOnOff</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/engines/SoOnOff.h&gt;</code></pre><p>Inputs from class SoOnOff:</p><p>SoSFTrigger on SoSFTrigger off SoSFTrigger toggle</p><p>Outputs from class SoOnOff:</p><p>(SoSFBool) isOn (SoSFBool) isOff</p><p>Methods from class SoOnOff:</p><pre><code>SoOnOff()</code></pre><p>Methods from class SoEngine:</p><pre><code>static SoType getClassTypeId()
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
<p>This engine has three triggers as input and two Boolean values as output. The <b>isOn</b> output is a switch that can be turned <b>on</b> or <b>off</b> by triggering the corresponding input. You can toggle the value by triggering the <b>toggle</b> input. By default <b>isOn</b> is FALSE. The <b>isOff</b> output value is the inverse of <b>isOn</b></p> <h2>INPUTS</h2><p><b>SoSFTrigger	</b><b></b><b>on</b> <br/> <br/> Turn the <b>isOn</b> switch on.</p>
<p> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>off</b> <br/> <br/> Turn the <b>isOn</b> switch off.</p>
<p> <br/> <br/> <b>SoSFTrigger	</b><b></b><b>toggle</b> <br/> <br/> Toggle the switch value.</p>
 <h2>OUTPUTS</h2><p><b>(SoSFBool)	</b><b></b><b>isOn</b><b></b> <br/> <br/> Switch value.</p>
<p> <br/> <br/> <b>(SoSFBool)	</b><b></b><b>isOff</b><b></b> <br/> <br/> The inverse of <b>isOn</b>.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoOnOff</b><b>()</b> <br/> <br/> Constructor.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>OnOff {</b>
on	
off	
toggle	
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEngineOutput</b></p>
