---
title: "rtcNewSharedBuffer(3)"
name: "rtcnewsharedbuffer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcnewsharedbuffer/"
description: "rtcNewSharedBuffer – The rtcNewSharedBuffer function creates a new shared data buffer object bound to the specified device (device argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcNewSharedBuffer - creates a new shared data buffer
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCBuffer rtcNewSharedBuffer(
  RTCDevice device,
  void* ptr,
  size_t byteSize
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcNewSharedBuffer function creates a new shared data buffer object bound to the specified device (device argument). The buffer object is reference counted with an initial reference count of 1. The buffer can be released using the rtcReleaseBuffer function.</p>
<p>At construction time, the pointer to the user-managed buffer data (ptr argument) including its size in bytes (byteSize argument) is provided to create the buffer. At buffer construction time no buffer data is allocated, but the buffer data provided by the application is used. The buffer data must remain valid for as long as the buffer may be used, and the user is responsible to free the buffer data when no longer required.</p>
<dl> 
 

</dl>
<p>The data pointer (ptr argument) must be aligned to 4 bytes; otherwise the rtcNewSharedBuffer function will fail.</p> <h3>EXIT STATUS</h3>
<p>On failure NULL is returned and an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewSharedBufferHostDevice], [rtcRetainBuffer], [rtcReleaseBuffer]</p>
