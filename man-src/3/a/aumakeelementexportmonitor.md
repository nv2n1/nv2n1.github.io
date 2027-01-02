---
title: "AuMakeElementExportMonitor(3)"
name: "aumakeelementexportmonitor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementexportmonitor/"
description: "AuMakeElementExportMonitor"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementExportMonitor</b> - initialize an ExportMonitor element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementExportMonitor(element, input, event_rate, format, num_tracks)
AuElement *element; /* RETURN */
unsigned short input;
unsigned short event_rate;
unsigned char format;
unsigned char num_tracks;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>input</i></dt> 
<dd>Specifies the index of the element to supply the audio data to monitor.</dd> 
<dt><i>event_rate</i></dt> 
<dd>Specifies the event rate for the monitor.</dd> 
<dt><i>format</i></dt> 
<dd>Specifies the format of the audio data. Currently, the following formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatSignedLinear16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><i>num_tracks</i></dt> 
<dd>Specifies the number of tracks in the audio data.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementExportMonitor</b> sets the <i>type</i> member of <i>element</i> to <b>AuElementTypeExportMonitor</b> and initializes the <i>exportmonitor</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementExportMonitor</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementAddConstant</b>, <b>AuMakeElementBundle</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementMultiplyConstant</b>, <b>AuMakeElementSum</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
