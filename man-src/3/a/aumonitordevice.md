---
title: "AuMonitorDevice(3)"
name: "aumonitordevice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumonitordevice/"
description: "AuMonitorDevice"
---

<h2><b>Name</b></h2>
<p><b>AuMonitorDevice</b> -</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuEventHandlerRec * AuMonitorDevice(server, sample_rate, input_device, output_device, volume, done_callback, callback_data, flow, volume_mult_element, monitor_element, status) AuServer *server; int sample_rate; AuDeviceID input_device; AuDeviceID output_device; AuFixedPoint volume; void (*done_callback) (AuServer *, AuEventHandlerRec *, AuEvent *, AuPointer); AuPointer callback_data; AuFlowID *flow; /* RETURN */ int *volume_mult_element; /* RETURN */ int *monitor_element; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>sample_rate</i></dt> 
<dd>Specifies the sample rate of the</dd> 
<dt><i>input_device</i></dt> 
 
<dt><i>output_device</i></dt> 
 
<dt><i>volume</i></dt> 
 
<dt><i>done_callback</i></dt> 
 
<dt><i>callback_data</i></dt> 
 
<dt><i>flow</i></dt> 
 
<dt><i>volume_mult_element</i></dt> 
 
<dt><i>monitor_element</i></dt> 
 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMonitorDevice</b></p> <h2><b>Errors</b></h2> <h2><b>See</b> <b>Also</b></h2>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
