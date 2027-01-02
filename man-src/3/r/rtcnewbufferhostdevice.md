---
title: "rtcNewBufferHostDevice(3)"
name: "rtcnewbufferhostdevice"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcnewbufferhostdevice/"
description: "rtcNewBufferHostDevice – The rtcNewBufferHostDevice function creates a new data buffer object of specified size in bytes (byteSize argument) that is bound to the specified device (device argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcNewBufferHostDevice - creates a new data buffer with 
  explicitly managed host and device memory allocations
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCBuffer rtcNewBufferHostDevice(
  RTCDevice device,
  size_t byteSize
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcNewBufferHostDevice function creates a new data buffer object of specified size in bytes (byteSize argument) that is bound to the specified device (device argument). The buffer object is reference counted with an initial reference count of 1. The returned buffer object can be released using the rtcReleaseBuffer API call. If Embree has SYCL support enabled and the SYCL device has no host unifed memory (e.g, a discrete GPU), the buffer allocates memory on the host and device explicitly. After the buffer is modified on the host rtcCommitBuffer can be used to synchronize host and device memory by copying the buffer content from the host to device. If the Embree version has no SYCL support or the SYCL device has host unified memory, the buffer will behave the same as a buffer created using rtcNewBuffer. The specified number of bytes are allocated at buffer construction time and deallocated when the buffer is destroyed.</p>
<dl> 
 

</dl> <h3>EXIT STATUS</h3>
<p>On failure NULL is returned and an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcCommitBuffer], [rtcNewBuffer], [rtcRetainBuffer], [rtcReleaseBuffer]</p>
