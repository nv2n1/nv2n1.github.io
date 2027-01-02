---
title: "rtcGetBufferDataDevice(3)"
name: "rtcgetbufferdatadevice"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetbufferdatadevice/"
description: "rtcGetBufferDataDevice – The rtcGetBufferDataDevice function returns a pointer to the buffer data of the specified buffer object (buffer argument) which can be used for accessing the data on the device."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetBufferDataDevice - gets a device pointer to the buffer data
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void* rtcGetBufferDataDevice(RTCBuffer buffer);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetBufferDataDevice function returns a pointer to the buffer data of the specified buffer object (buffer argument) which can be used for accessing the data on the device. If Embree has no SYCL support or the SYCL device has host unified memory, the pointer is equal to the pointer returned by rtcGetBufferData.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetBufferData], [rtcNewBuffer]</p>
