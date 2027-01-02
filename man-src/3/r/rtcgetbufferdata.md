---
title: "rtcGetBufferData(3)"
name: "rtcgetbufferdata"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetbufferdata/"
description: "rtcGetBufferData – The rtcGetBufferData function returns a pointer to the buffer data of the specified buffer object (buffer argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetBufferData - gets a pointer to the buffer data
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void* rtcGetBufferData(RTCBuffer buffer);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetBufferData function returns a pointer to the buffer data of the specified buffer object (buffer argument). If the buffer was created using rtcNewBufferHostDevice and the SYCL device has no host unified memory, this pointer is only valid on the host. To get a device pointer in this case, use rtcGetBufferDataDevice.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetBufferDataDevice], [rtcNewBuffer], [rtcNewBufferHostDevice]</p>
