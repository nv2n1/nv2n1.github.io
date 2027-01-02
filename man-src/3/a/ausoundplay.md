---
title: "AuSoundPlay(3)"
name: "ausoundplay"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundplay/"
description: "AuSoundPlay"
---

<h2><b>Name</b></h2>
<p><b>AuSoundPlay</b> - create a flow to play audio from any source.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;</code></pre><p>AuEventHandlerRec *AuSoundPlay(server, destination, volume, mode, sound_data, flow ,volume_mult_elem, monitor_element, status) AuServer *server; AuDeviceID destination; AuFixedPoint volume; int mode; AuSoundDataPtr sound_data; AuFlowID *flow; /* RETURN */ int *volume_mult_elem; /* RETURN */ int *monitor_element; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>destination</i></dt> 
<dd>Specifies the device to output the audio data.</dd> 
<dt><i>volume</i></dt> 
<dd>Specifies the volume.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the line mode for the output device. Currently the following line modes are defined: <b>AuDeviceOutputModeNone</b>, <b>AuDeviceOutputModeSpeaker</b>, <b>AuDeviceOutputModeHeadphone</b>, <b>AuDeviceOutputModeLineOut</b>.</dd> 
<dt><i>sound_data</i></dt> 
<dd>Specifies the sound information.</dd> 
<dt><i>flow</i></dt> 
<dd>If non-NULL, returns the flow ID.</dd> 
<dt><i>volume_mult_elem</i></dt> 
<dd>If non-NULL, returns the index of the volume multipler element.</dd> 
<dt><i>monitor_element</i></dt> 
<dd>If non-NULL, include an ExportMonitor element in the flow and return it's index.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundPlay</b> creates a flow to play audio from any source on <i>device</i> and returns a pointer to the event handler created or NULL if there was an error. The <i>sound_data</i> structure contains the necessary information about the audio format and the data handling function.</p> <h2><b>Errors</b></h2>
<p><b>AuBadDevice</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundPlayFromBucket</b>, <b>AuSoundPlayFromData</b>, <b>AuSoundPlayFromFile</b>, <b>AuSoundPlaySynchronousFromFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
