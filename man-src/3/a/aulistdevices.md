---
title: "AuListDevices(3)"
name: "aulistdevices"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aulistdevices/"
description: "AuListDevices"
---

<h2><b>Name</b></h2>
<p><b>AuListDevices</b> - list devices</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuDeviceAttributes *AuListDevices(server, valuemask, attributes, ndevices, status) AuServer *server; AuMask valuemask; AuDeviceAttributes *attributes; int *ndevices; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>valuemask</i></dt> 
<dd>Specifies which device attributes are defined in the attributes argument. This must be a bitwise inclusive OR of zero or more of these constants: <b>AuCompCommonIDMask</b>, <b>AuCompCommonKindMask</b>, <b>AuCompCommonUseMask</b>, <b>AuCommonFormatMask</b>, <b>AuCommonNumTracksMask</b>, <b>AuCommonAccessMask</b>, <b>AuCommonDescriptionMask</b>, <b>AuCompDeviceMinSampleRateMask</b>, <b>AuCompDeviceMaxSampleRateMask</b>, <b>AuCompDeviceLocationMask</b>, <b>AuCompDeviceGainMask</b>, <b>AuCompDeviceLineModeMask</b>, <b>AuCompDeviceChildrenMask</b>, or <b>AuCompDeviceMasks</b>. If valuemask is zero, the attributes are ignored and are not referenced.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the structure from which the values (as specified by the value mask) are to be taken.</dd> 
<dt><i>ndevices</i></dt> 
<dd>Returns the number of devices in the returned list.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuListDevices</b> returns a list of devices whose attributes match those values in <i>attributes</i> specified by <i>valuemask</i>, or NULL, with <i>ndevices</i> set to 0, if there was an error. Use <b>AuFreeDeviceList</b> to release the memory in the list when its nolonger needed.</p> <h2><b>Errors</b></h2>
<p><b>AuBadLength</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetDeviceAttributes</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
