---
title: "AuSoundRecord(3)"
name: "ausoundrecord"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundrecord/"
description: "AuSoundRecord"
---

<h2><b>Name</b></h2>
<p><b>AuSoundRecord</b> - create a flow to record audio to any destination.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;</code></pre><p>AuEventHandlerRec *AuSoundRecord(server, source, gain, num_samples, mode, sound_data, flow, volume_mult_elem, status) AuServer *server; AuDeviceID source; AuFixedPoint gain; AuUint32 num_samples; int mode; AuSoundDataPtr sound_data; AuFlowID *flow; /* RETURN */ int *volume_mult_elem; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>source</i></dt> 
<dd>Specifies the input device to use.</dd> 
<dt><i>gain</i></dt> 
<dd>Specifies the gain for the input device.</dd> 
<dt><i>num_samples</i></dt> 
<dd>Specifies the number of samples to record.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the line mode for the input device. Currently the following line modes are defined: <b>AuDeviceInputModeNone</b>, <b>AuDeviceInputModeLineIn</b>, <b>AuDeviceInputModeMicrophone</b>.</dd> 
<dt><i>sound_data</i></dt> 
<dd>Specifies the sound information.</dd> 
<dt><i>flow</i></dt> 
<dd>If non-NULL, returns the flow ID.</dd> 
<dt><i>volume_mult_elem</i></dt> 
<dd>Accord to the comment in the source, not implemented.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundRecord</b> creates a flow to record audio from <i>source</i> to any destination and returns a pointer to the event handler created or NULL if there was an error. The <i>sound_data</i> structure contains the necessary information about the audio format and the data handling function.</p> <h2><b>Errors</b></h2>
<p><b>AuBadDevice</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundRecordToBucket</b>, <b>AuSoundRecordToData</b>, <b>AuSoundRecordToFile</b>, <b>AuSoundRecordToFileN</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
