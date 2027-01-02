---
title: "AuMakeElementImportWaveForm(3)"
name: "aumakeelementimportwaveform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementimportwaveform/"
description: "AuMakeElementImportWaveForm"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementImportWaveForm</b> - initialize an ImportWaveForm element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementImportWaveForm(element, sample_rate, wave_form, num_samples, freq, num_actions, actions)
AuElement *element; /* RETURN */
unsigned short sample_rate;
int wave_form;
AuInt32 freq;
AuInt32 num_samples;
int num_actions;
AuElementAction *actions;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>sample_rate</i></dt> 
<dd>Specifies the sample rate of the audio data.</dd> 
<dt><i>wave_form</i></dt> 
<dd>Specifies the waveform to use. Currently, the following waveforms are defined: <b>AuWaveFormSquare</b>, <b>AuWaveFormSine</b>, <b>AuWaveFormSaw</b>, and <b>AuWaveFormConstant.</b></dd> 
<dt><i>freq</i></dt> 
<dd>Specifies the frequency of the waveform.</dd> 
<dt><i>num_samples</i></dt> 
<dd>Specifies the number of samples to read. Use <b>AuUnlimitedSamples</b> to indicate an unlimited number of samples.</dd> 
<dt><i>num_actions</i></dt> 
<dd>Specifies the number of actions in <i>actions</i>.</dd> 
<dt><i>actions</i></dt> 
<dd>Specifies the list of actions to associate with this element. Entries in this list can be initialized with <b>AuMakeChangeStateAction</b>, <b>AuMakeSendNotifyAction</b>, and <b>AuMakeNoopAction</b>. May be NULL.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementImportWaveForm</b> sets the <i>type</i> member of <i>element</i> to <b>AuElementTypeImportWaveForm</b> and initializes the <i>importwaveform</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementImportWaveForm</b> is implemented as a macro.</p> <h2><b>Note</b>S</h2>
<p>A server might not support all the waveforms currently defined.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementAddConstant</b>, <b>AuMakeElementBundle</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportMonitor</b> <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementMultiplyConstant</b>, <b>AuMakeElementSum</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
