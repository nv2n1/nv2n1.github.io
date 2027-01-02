---
title: "AuGetDeviceAttributes(3)"
name: "augetdeviceattributes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetdeviceattributes/"
description: "AuGetDeviceAttributes"
---

<h2><b>Name</b></h2>
<p><b>AuGetDeviceAttributes</b> - get device attributes</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuDeviceAttributes *AuGetDeviceAttributes(server, device, status) AuServer *server; AuDeviceID device; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>device</i></dt> 
<dd>Specifies the ID of the audio device.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetDeviceAttributes</b> returns the current attributes for the specified device, or NULL if there was an error. Use <b>AuFreeDeviceAttributes</b> to free this structure when no longer needed.</p> <h2><b>Errors</b></h2>
<p><b>AuBadDevice</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSetDeviceAttributes</b>, <b>AuListDevices</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
