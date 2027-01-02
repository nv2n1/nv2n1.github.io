---
title: "rtcSetNewGeometryBuffer(3)"
name: "rtcsetnewgeometrybuffer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetnewgeometrybuffer/"
description: "rtcSetNewGeometryBuffer – The rtcSetNewGeometryBuffer function creates a new data buffer of specified format (format argument), byte stride (byteStride argument), and number of items (itemCount..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetNewGeometryBuffer - creates and assigns a new data buffer to
  the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void* rtcSetNewGeometryBuffer(
  RTCGeometry geometry,
  enum RTCBufferType type,
  unsigned int slot,
  enum RTCFormat format,
  size_t byteStride,
  size_t itemCount
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetNewGeometryBuffer function creates a new data buffer of specified format (format argument), byte stride (byteStride argument), and number of items (itemCount argument), and assigns it to a geometry buffer slot (type and slot argument) of the specified geometry (geometry argument). The buffer data is managed internally and automatically freed when the geometry is destroyed.</p>
<p>The byte stride (byteStride argument) must be aligned to 4 bytes; otherwise the rtcSetNewGeometryBuffer function will fail.</p>
<p>The allocated buffer will be automatically over-allocated slightly when used as a vertex buffer, where a requirement is that each buffer element should be readable using 16-byte SSE load instructions.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSetGeometryBuffer], [rtcSetSharedGeometryBuffer]</p>
