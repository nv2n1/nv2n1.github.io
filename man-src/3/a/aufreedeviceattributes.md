---
title: "AuFreeDeviceAttributes(3)"
name: "aufreedeviceattributes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufreedeviceattributes/"
description: "AuFreeDeviceAttributes"
---

<h2><b>Name</b></h2>
<p><b>AuFreeDeviceAttributes</b> - free memory used by lists of device attributes</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuFreeDeviceAttributes(server, nattributes, attributes)
AuServer *server;
int nattributes;
AuDeviceAttributes *attributes;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>nattributes</i></dt> 
<dd>Specifies the number of device attributes to free.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies a single device attribute structure returned by <b>AuGetDeviceAttributes</b> or a list of device attributes returned by <b>AuListDevices</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFreeDeviceAttributes</b> frees the memory allocated by <b>AuGetDeviceAttributes</b> or <b>AuListDevices</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
