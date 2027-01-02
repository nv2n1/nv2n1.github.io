---
title: "AuMakeElementImportClient(3)"
name: "aumakeelementimportclient"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementimportclient/"
description: "AuMakeElementImportClient"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementImportClient</b> - initialize an ImportClient element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementImportClient(element, sample_rate, format, num_tracks, discard, max_samples, low_water_mark, num_actions, actions)
AuElement *element; /* RETURN */
unsigned short sample_rate;
unsigned char format;
unsigned char num_tracks;
unsigned char discard;
AuUint32 max_samples;
AuUint32 low_water_mark;
int num_actions;
AuElementAction *actions;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>sample_rate</i></dt> 
<dd>Specifies the sample rate of the audio data.</dd> 
<dt><i>format</i></dt> 
<dd>Specifies the format of the audio data. Currently, the following formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatSignedLinear16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><i>num_tracks</i></dt> 
<dd>Specifies the number of tracks in the audio data.</dd> 
<dt><i>discard</i></dt> 
<dd>Specifies if the import should be paused initally. Normally <b>AuTrue</b>. <b>AuFalse</b> may crash the server.</dd> 
<dt><i>max_samples</i></dt> 
<dd>Specifies the maximum number of samples to accept in a single read. Ignored for &quot;trivial&quot; flows.</dd> 
<dt><i>low_water_mark</i></dt> 
<dd>Specifies when to request additional audio data from the client application. When this number of samples are left in the buffer, and an EOF hasn't been received, a NotifyEvent with <i>kind</i> set to <b>AuElementNotifyKindLowWater</b> will be sent to the client application.</dd> 
<dt><i>num_actions</i></dt> 
<dd>Specifies the number of actions in <i>actions</i>.</dd> 
<dt><i>actions</i></dt> 
<dd>Specifies the list of actions to associate with this element. Entries in this list can be initialized with <b>AuMakeChangeStateAction</b>, <b>AuMakeSendNotifyAction</b>, and <b>AuMakeNoopAction</b>. May be NULL.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementImportClient</b> sets the <i>type</i> of <i>element</i> to <b>AuElementTypeImportClient</b> and initializes the <i>importclient</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementImportClient</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementAddConstant</b>, <b>AuMakeElementBundle</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportMonitor</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementMultiplyConstant</b>, <b>AuMakeElementSum</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
