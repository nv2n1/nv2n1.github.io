---
title: "rtcNewBuffer(3)"
name: "rtcnewbuffer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcnewbuffer/"
description: "rtcNewBuffer – The rtcNewBuffer function creates a new data buffer object of specified size in bytes (byteSize argument) that is bound to the specified device (device argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcNewBuffer - creates a new data buffer
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCBuffer rtcNewBuffer(
  RTCDevice device,
  size_t byteSize
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcNewBuffer function creates a new data buffer object of specified size in bytes (byteSize argument) that is bound to the specified device (device argument). The buffer object is reference counted with an initial reference count of 1. The returned buffer object can be released using the rtcReleaseBuffer API call. The specified number of bytes are allocated at buffer construction time and deallocated when the buffer is destroyed.</p>
<dl> 
 

</dl>
<p>If the device is a Embree SYCL device, the buffer will be allocated using SYCL USM shared memory, i.e. the buffer can be accessed on the host and device (GPU) and the SYCL runtime will handle buffer transfers automatically.</p>
<p>For precise control over when memory is copied from host to device, a buffer can also be created using rtcNewBufferHostDevice.</p> <h3>EXIT STATUS</h3>
<p>On failure NULL is returned and an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewBufferHostDevice], [rtcRetainBuffer], [rtcReleaseBuffer]</p>
