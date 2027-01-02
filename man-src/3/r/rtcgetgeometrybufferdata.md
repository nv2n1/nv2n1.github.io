---
title: "rtcGetGeometryBufferData(3)"
name: "rtcgetgeometrybufferdata"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometrybufferdata/"
description: "rtcGetGeometryBufferData – The rtcGetGeometryBufferData function returns a pointer to the first element of the buffer view attached to the specified buffer type and slot (type and slot argument) of the..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryBufferData - gets pointer to
  the first buffer view element
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void* rtcGetGeometryBufferData(
  RTCGeometry geometry,
  enum RTCBufferType type,
  unsigned int slot
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryBufferData function returns a pointer to the first element of the buffer view attached to the specified buffer type and slot (type and slot argument) of the geometry (geometry argument).</p>
<p>If the device associated with geometry is a SYCL device, the returned pointer only accessible on the host. The function rtcGetGeometryBufferDataDevice can be used to get a pointer accessible on the SYCL device. #### EXIT STATUS</p>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetGeometryBufferDataDevice], [rtcSetGeometryBuffer], [rtcSetSharedGeometryBuffer], [rtcSetNewGeometryBuffer]</p>
