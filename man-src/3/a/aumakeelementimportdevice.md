---
title: "AuMakeElementImportDevice(3)"
name: "aumakeelementimportdevice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementimportdevice/"
description: "AuMakeElementImportDevice"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementImportDevice</b> - initialize an ImportDevice element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementImportDevice(element, sample_rate, device, num_samples, num_actions, actions)
AuElement *element; /* RETURN */
unsigned short sample_rate;
AuDeviceID device;
AuUint32 num_samples;
int num_actions;
AuElementAction *actions;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>sample_rate</i></dt> 
<dd>Specifies the sample rate of the audio data.</dd> 
<dt><i>device</i></dt> 
<dd>Specifies the ID of the device to read the audio data from.</dd> 
<dt><i>num_samples</i></dt> 
<dd>Specifies the number of samples to read from the device. Use <b>AuUnlimitedSamples</b> to indicate an unlimited number of samples.</dd> 
<dt><i>num_actions</i></dt> 
<dd>Specifies the number of actions in <i>actions</i>.</dd> 
<dt><i>actions</i></dt> 
<dd>Specifies the list of actions to associate with this element. Entries in this list can be initialized with <b>AuMakeChangeStateAction</b>, <b>AuMakeSendNotifyAction</b>, and <b>AuMakeNoopAction</b>. May be NULL.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementImportDevice</b> sets the <i>type</i> member of <i>element</i> to <b>AuElementTypeImportDevice</b> and initializes the <i>importdevice</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementImportDevice</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementAddConstant</b>, <b>AuMakeElementBundle</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportMonitor</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementMultiplyConstant</b>, <b>AuMakeElementSum</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
