---
title: "AuSoundRecordToBucket(3)"
name: "ausoundrecordtobucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundrecordtobucket/"
description: "AuSoundRecordToBucket"
---

<h2><b>Name</b></h2>
<p><b>AuSoundRecordToBucket</b> - create a flow to record to a bucket.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;</code></pre><p>AuEventHandlerRec *AuSoundRecordToBucket(server, destination, source, gain, callback, callback_data, mode, flow, volume_mult_elem, status) AuServer *server; AuBucketID destination; AuDeviceID source; AuFixedPoint gain; void (*callback) (AuServer *, AuEventHandlerRec *, AuEvent *, AuPointer); AuPointer callback_data; int mode; AuFlowID *flow; /* RETURN */ int *volume_mult_elem; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>destination</i></dt> 
<dd>Specifies the bucket to record to.</dd> 
<dt><i>source</i></dt> 
<dd>Specifies the input device to record from.</dd> 
<dt><i>gain</i></dt> 
<dd>Specifies the gain for the input device.</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the procedure to be called for additional event processing.</dd> 
<dt><i>callback_data</i></dt> 
<dd>Specifies any additional arguments to be passed to the callback.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the line mode for the input device. Currently the following line modes are defined: <b>AuDeviceInputModeNone</b>, <b>AuDeviceInputModeLineIn</b>, <b>AuDeviceInputModeMicrophone</b>.</dd> 
<dt><i>flow</i></dt> 
<dd>If non-NULL, returns the flow ID.</dd> 
<dt><i>volume_mult_elem</i></dt> 
<dd>According to the comment in the source, not implemented.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundRecordToBucket</b> creates a flow to record from <i>source</i> into <i>destination</i> and returns a pointer to the event handler created or NULL if there was an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadBucket</b>, <b>AuBadDevice</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundRecord</b>, <b>AuSoundRecordToData</b>, <b>AuSoundRecordToFile</b>, <b>AuSoundRecordToFileN</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
