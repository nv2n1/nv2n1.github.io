---
title: "AuServer(3)"
name: "auserver"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auserver/"
description: "AuServer"
---

<h2><b>Name</b></h2>
<p><b>AuServer</b> - AuServer structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef struct _AuServer <br/> { <br/> . . . <br/> }<b>AuServer</b>;</p> <h2>MACROS</h2>
<p>Do not dereference the members of the <b>AuServer</b> structure directly. Instead use the access macros.</p>
<p><i>server</i> is a pointer to a <b>AuServer</b> structure.</p>
<dl> 
<dt><b>AuServerConnectionNumber</b>(<i>server</i>)</dt> 
<dd>Accesses the int connection number.</dd> 
<dt><b>AuServerQLength</b>(<i>server</i>)</dt> 
<dd>Accesses the int value with the length of the input queue.</dd> 
<dt><b>AuServerVendor</b>(<i>server</i>)</dt> 
<dd>Accesses the NUL-terminated string giving the identification of the audio server vendor.</dd> 
<dt><b>AuServerProtocolMajorVersion</b>(<i>server</i>)</dt> 
<dd>Accesses the int value of the major protocol revision number of the audio server.</dd> 
<dt><b>AuServerProtocolMinorVersion</b>(<i>server</i>)</dt> 
<dd>Accesses the int value of the minor protocol revision number of the audio server.</dd> 
<dt><b>AuServerVendorRelease</b>(<i>server</i>)</dt> 
<dd>Accesses the int value with the release number of the audio server.</dd> 
<dt><b>AuServerString</b>(<i>server</i>)</dt> 
<dd>Accesses the NUL-terminated string giving the server name.</dd> 
<dt><b>AuServerNextRequest</b>(<i>server</i>)</dt> 
<dd>Accesses the <b>AuUint32</b> serial ID of the next protocol request to be sent.</dd> 
<dt><b>AuServerLastKnownRequestProcessed</b>(<i>server</i>)</dt> 
<dd>Accesses the <b>AuUint32</b> serial ID of the last known protocol request sent.</dd> 
<dt><b>AuServerResourceBase</b>(<i>server</i>)</dt> 
<dd>Accesses the <b>AuID</b> base used in constructing resource ID's.</dd> 
<dt><b>AuServerResourceMask</b>(<i>server</i>)</dt> 
<dd>Accesses the <b>AuID</b> mask used in constructing resource ID's.</dd> 
<dt><b>AuServerMinSampleRate</b>(<i>server</i>)</dt> 
<dd>Accesses the int value with the minimum sample rate supported by the server.</dd> 
<dt><b>AuServerMaxSampleRate</b>(<i>server</i>)</dt> 
<dd>Accesses the int value with the maximum sample rate supported by the server.</dd> 
<dt><b>AuServerMaxTracks</b>(<i>server</i>)</dt> 
<dd>Accesses the int value indicating the maximum number of tracks supported by the server.</dd> 
<dt><b>AuServerNumFormats</b>(<i>server</i>)</dt> 
<dd>Accesses the int value indicating the number of formats supported by the server.</dd> 
<dt><b>AuServerNumElementTypes</b>(<i>server</i>)</dt> 
<dd>Accesses the int value indicating the number of element types supported by the server.</dd> 
<dt><b>AuServerNumWaveForms</b>(<i>server</i>)</dt> 
<dd>Accesses the int value indicating the number of waveform generators supported by the server.</dd> 
<dt><b>AuServerNumActions</b>(<i>server</i>)</dt> 
<dd>Accesses the int value indicating the number of actions supported by the server.</dd> 
<dt><b>AuServerNumDevices</b>(<i>server</i>)</dt> 
<dd>Accesses the int value indicating the number of server devices.</dd> 
<dt><b>AuServerNumBuckets</b>(<i>server</i>)</dt> 
<dd>Accesses the int value indicating the number of server buckets.</dd> 
<dt><b>AuServerFormat</b>(<i>server</i>, <i>n</i>)</dt> 
<dd>Accesses the int value of the <i>n</i>'th format supported by the server.</dd> 
<dt><b>AuServerElementType</b>(<i>server</i>, <i>n</i>)</dt> 
<dd>Accesses the int value of the <i>n</i>'th element supported by the server.</dd> 
<dt><b>AuServerWaveForm</b>(<i>server</i>, <i>n</i>)</dt> 
<dd>Accesses the int value of the <i>n</i>'th waveform supported by the server.</dd> 
<dt><b>AuServerAction</b>(<i>server</i>, <i>n</i>)</dt> 
<dd>Accesses the int value of the <i>n</i>'th action supported by the server.</dd> 
<dt><b>AuServerDevice</b>(<i>server</i>, <i>n</i>)</dt> 
<dd>Accesses the <b>AuDeviceAttributes</b> structure of the <i>n</i>'th server device.</dd> 
<dt><b>AuServerBucket</b>(<i>server</i>, <i>n</i>)</dt> 
<dd>Accesses the <b>AuBucketAttributes</b> structure of the <i>n</i>'th server bucket.</dd> 
<dt><b>AuClientOfID</b>(<i>server</i>, <i>resource</i>)</dt> 
<dd>Extracts the ClientID from <i>resource</i>.</dd> 
<dt><b>AuID</b> <b>AuAllocID</b>(<i>server</i>)</dt> 
<dd>Invokes the ID allocator function.</dd>
</dl> <h2><b>Description</b></h2>
<p>The <b>AuServer</b> structure describes the connection to the audio server.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuCloseServer.</b></p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
