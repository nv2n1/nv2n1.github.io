---
title: "AuSoundPlayFromData(3)"
name: "ausoundplayfromdata"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundplayfromdata/"
description: "AuSoundPlayFromData"
---

<h2><b>Name</b></h2>
<p><b>AuSoundPlayFromData</b> - create a flow to play from memory.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;</code></pre><p>AuEventHandlerRec *AuSoundPlayFromData(server, sound, data, destination, volume, callback, callback_data, flow, volume_mult_elem, monitor_element, status) AuServer *server; Sound sound; AuPointer data; AuDeviceID destination; AuFixedPoint volume; void (*callback) (AuServer *, AuEventHandlerRec *, AuEvent *, AuPointer); AuPointer callback_data; AuFlowID *flow; /* RETURN */ int *volume_mult_elem; /* RETURN */ int *monitor_element; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>sound</i></dt> 
<dd>Specifies the description of the audio data.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the audio data to play.</dd> 
<dt><i>destination</i></dt> 
<dd>Specifies the device to play the data on.</dd> 
<dt><i>volume</i></dt> 
<dd>Specifies the volume.</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the procedure to be called for additional event processing.</dd> 
<dt><i>callback_data</i></dt> 
<dd>Specifies any additional arguments to be passed the callback.</dd> 
<dt><i>flow</i></dt> 
<dd>If non-NULL, returns the flow ID.</dd> 
<dt><i>volume_mult_elem</i></dt> 
<dd>If non-NULL, returns the index of the volume multipler element.</dd> 
<dt><i>monitor_element</i></dt> 
<dd>If non-NULL, include an ExportMonitor element in the flow and return it's index.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundPlayFromData</b> creates a flow to play <i>data</i> on <i>device</i> and returns a pointer to the event handler created or NULL if there was an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadAlloc</b>, <b>AuBadDevice</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundPlay</b>, <b>AuSoundPlayFromBucket</b>, <b>AuSoundPlayFromFile</b>, <b>AuSoundPlaySynchronousFromFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
