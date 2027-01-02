---
title: "AuSetDeviceAttributes(3)"
name: "ausetdeviceattributes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausetdeviceattributes/"
description: "AuSetDeviceAttributes"
---

<h2><b>Name</b></h2>
<p><b>AuSetDeviceAttributes</b> - set device attributes</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuSetDeviceAttributes(server, device, valuemask, attributes, status) AuServer *server; AuDeviceID device; AuMask valuemask; AuDeviceAttributes *attributes; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>device</i></dt> 
<dd>Specifies the ID of the device.</dd> 
<dt><i>valuemask</i></dt> 
<dd>Specifies which values in <i>attributes</i> to used. This must be a bitwise inclusive OR of one or more of these constants: <b>AuCompCommonIDMask</b>, <b>AuCompCommonKindMask</b>, <b>AuCompCommonUseMask</b>, <b>AuCommonFormatMask</b>, <b>AuCommonNumTracksMask</b>, <b>AuCommonAccessMask</b>, <b>AuCommonDescriptionMask</b>, <b>AuCompDeviceGainMask</b>, or <b>AuCompDeviceLineModeMask</b>.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the structure from which the values (as specified by the value mask) are to be taken.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSetDeviceAttributes</b> sets the attributes of <i>device</i> using only those values in <i>attributes</i> specified by <i>valuemask</i>. Attempting to change attributes not marked as changable will fail with a <b>AuBadValue</b> error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadDevice</b>, <b>AuBadLength</b>, <b>AuBadValue</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetDeviceAttributes</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
