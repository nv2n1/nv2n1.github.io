---
title: "AuSoundRecordToFileN(3)"
name: "ausoundrecordtofilen"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundrecordtofilen/"
description: "AuSoundRecordToFileN"
---

<h2><b>Name</b></h2>
<p><b>AuSoundRecordToFileN</b> -</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;
AuEventHandlerRec *AuSoundRecordToFileN(server, filename, source, gain, num_samples, callback, callback_data, mode, file_format, comment, rate, data_format, flow, volume_mult_elem, status)
AuServer *server;
char *filename;
AuDeviceID source;
AuFixedPoint gain;
AuUint32 num_samples;
void (*callback)(AuServer *, AuEventHandlerRec *, AuEvent *, AuPointer);
AuPointer callback_data;
int mode;
int file_format;
char * comment;
AuUint32 rate;
int data_format;
AuFlowID *flow;
int *volume_mult_elem;
AuStatus *status;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>filename</i></dt> 
<dd>Specifies the name of the file to record to.</dd> 
<dt><i>source</i></dt> 
<dd>Specifies the input device to record from.</dd> 
<dt><i>gain</i></dt> 
<dd>Specifies the gain for the input device.</dd> 
<dt><i>num_samples</i></dt> 
<dd>Specifies the number of samples to record. Use <b>AuUnlimitedSamples</b> to record an unlimited number of samples.</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the procedure to be called for additional event processing.</dd> 
<dt><i>callback_data</i></dt> 
<dd>Specifies any additional arguments to be passed to callback.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the line mode for the input device. Currently the following line modes are defined: <b>AuDeviceInputModeNone</b>, <b>AuDeviceInputModeLineIn</b>, <b>AuDeviceInputModeMicrophone</b>.</dd> 
<dt><i>file_format</i></dt> 
<dd>Specifies the file format. Currently, the following file formats are supported: <b>SoundFileFormatSnd</b>, <b>SoundFileFormatVoc</b>, <b>SoundFileFormatWave</b>, <b>SoundFileFormatAiff</b>, <b>SoundFileFormatSvx</b>.</dd> 
<dt><i>comment</i></dt> 
<dd>Specifies a comment to embedded in the file.</dd> 
<dt><i>rate</i></dt> 
<dd>Specifies the sample rate to record at.</dd> 
<dt><i>data_format</i></dt> 
<dd>Specifies the data format. Currently, the following data formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatSignedLinear16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><i>flow</i></dt> 
<dd>If non-NULL, returns the flow ID.</dd> 
<dt><i>volume_mult_elem</i></dt> 
<dd>Accord to the comment in the source, not implemented.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundRecordToFileN</b> creates a flow to record from <i>source</i> into <i>filename</i> and returns a pointer to the event handler created or NULL if there was an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadDevice</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundRecord</b>, <b>AuSoundRecordToBucket</b>, <b>AuSoundRecordToData</b>, <b>AuSoundRecordToFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
