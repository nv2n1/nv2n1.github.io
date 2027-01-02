---
title: "rtcSetGeometryBuffer(3)"
name: "rtcsetgeometrybuffer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometrybuffer/"
description: "rtcSetGeometryBuffer – The rtcSetGeometryBuffer function binds a view of a buffer object (buffer argument) to a geometry buffer type and slot (type and slot argument) of the specified geometry..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometryBuffer - assigns a view of a buffer to the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometryBuffer(
  RTCGeometry geometry,
  enum RTCBufferType type,
  unsigned int slot,
  enum RTCFormat format,
  RTCBuffer buffer,
  size_t byteOffset,
  size_t byteStride,
  size_t itemCount
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetGeometryBuffer function binds a view of a buffer object (buffer argument) to a geometry buffer type and slot (type and slot argument) of the specified geometry (geometry argument).</p>
<p>One can specify the start of the first buffer element in bytes (byteOffset argument), the byte stride between individual buffer elements (byteStride argument), the format of the buffer elements (format argument), and the number of elements to bind (itemCount).</p>
<p>The start address (byteOffset argument) and stride (byteStride argument) must be both aligned to 4 bytes, otherwise the rtcSetGeometryBuffer function will fail.</p>
<p>After successful completion of this function, the geometry will hold a reference to the buffer object.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSetSharedGeometryBuffer], [rtcSetNewGeometryBuffer]</p>
