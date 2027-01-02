---
title: "AuMakeElementExportClient(3)"
name: "aumakeelementexportclient"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementexportclient/"
description: "AuMakeElementExportClient"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementExportClient</b> - initialize an ExportClient element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementExportClient(element, input, sample_rate, format, num_tracks, discard, max_samples, high_water_mark, num_actions, actions)
AuElement *element; /* RETURN */
unsigned short input;
unsigned short sample_rate;
unsigned char format;
unsigned char num_tracks;
unsigned char discard;
AuUint32 max_samples;
AuUint32 high_water_mark;
int num_actions;
AuElementAction *actions;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>input</i></dt> 
<dd>Specifies the index of the element to supply the audio data to this element.</dd> 
<dt><i>sample_rate</i></dt> 
<dd>Specifies the sample rate of the audio data.</dd> 
<dt><i>format</i></dt> 
<dd>Specifies the format of the audio data. Currently, the following formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatSignedLinear16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><i>num_tracks</i></dt> 
<dd>Specifies the number of tracks in the audio data.</dd> 
<dt><i>discard</i></dt> 
<dd>Specifies if the flow should pause initially. Normally <b>AuTrue</b>.</dd> 
<dt><i>max_samples</i></dt> 
<dd>Specifies the maximum number of samples to send to the client in a single write. Ignored for &quot;trivial&quot; flows.</dd> 
<dt><i>high_water_mark</i></dt> 
<dd>Specifies when to tell the client application to read the audio data from the server. When this number of samples is reached in the buffer, an ElementNotify event with <i>kind</i> set to <b>AuElementNotifyKindHighWater</b> will be sent to the client application.</dd> 
<dt><i>num_actions</i></dt> 
<dd>Specifies the number of actions in <i>actions</i>.</dd> 
<dt><i>actions</i></dt> 
<dd>Specifies the list of actions to associate with this element. Entries in this list can be initialized with <b>AuMakeChangeStateAction</b>, <b>AuMakeSendNotifyAction</b>, and <b>AuMakeNoopAction</b>. May be NULL.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementExportClient</b> sets the <i>type</i> member of <i>element</i> to <b>AuElementTypeExportClient</b> and initializes the <i>exportclient</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementExportClient</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuElementNotifyEvent</b>, <b>AuMakeElementAddConstant</b>, <b>AuMakeElementBundle</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportMonitor</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementMultiplyConstant</b>, <b>AuMakeElementSum</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
