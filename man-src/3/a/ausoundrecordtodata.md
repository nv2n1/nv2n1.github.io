---
title: "AuSoundRecordToData(3)"
name: "ausoundrecordtodata"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundrecordtodata/"
description: "AuSoundRecordToData"
---

<h2><b>Name</b></h2>
<p><b>AuSoundRecordToData</b> - create a flow to record to memory.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;
AuEventHandlerRec *AuSoundRecordToData(server, sound, data, source, gain, callback, callback_data, line_mode, flow, volume_mult_elem, status)
AuServer *server;
Sound sound;
AuPointer data;
AuDeviceID source;
AuFixedPoint gain;
void (*callback) (AuServer *, AuEventHandlerRec *, AuEvent *, AuPointer);
AuPointer callback_data;
int line mode;
AuFlowID *flow;
int *volume_mult_elem;
AuStatus *status;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>sound</i></dt> 
<dd>Specifies the description if the audio data.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies where to write the data.</dd> 
<dt><i>Source</i></dt> 
<dd>Specifies the input device to record from.</dd> 
<dt><i>gain</i></dt> 
<dd>Specifies the gain for the input device.</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the procedure to be called for additional event processing.</dd> 
<dt><i>callback_data</i></dt> 
<dd>Specifies any additional arguments to be passed to callback.</dd> 
<dt><i>line_mode</i></dt> 
<dd>Specifies the line mode for the input device. Currently the following line modes are defined: <b>AuDeviceInputModeNone</b>, <b>AuDeviceInputModeLineIn</b>, <b>AuDeviceInputModeMicrophone</b>.</dd> 
<dt><i>flow</i></dt> 
<dd>If non-NULL, returns the flow ID.</dd> 
<dt><i>volume_mult_elem</i></dt> 
<dd>Accord to the comment in the source, not implemented.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundRecordToData</b> creates a flow to record from <i>source</i> to <i>data</i> and returns the event handler created or NULL if there was an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadDevice</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundRecord</b>, <b>AuSoundRecordToBucket</b>, <b>AuSoundRecordToFile</b>. <b>AuSoundRecordToFileN</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
