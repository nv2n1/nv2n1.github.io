---
title: "rtcUpdateGeometryBuffer(3)"
name: "rtcupdategeometrybuffer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcupdategeometrybuffer/"
description: "rtcUpdateGeometryBuffer – The rtcUpdateGeometryBuffer function marks the buffer view bound to the specified buffer type and slot (type and slot argument) of a geometry (geometry argument) as modified."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcUpdateGeometryBuffer - marks a buffer view bound to the geometry
  as modified
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcUpdateGeometryBuffer(
  RTCGeometry geometry,
  enum RTCBufferType type,
  unsigned int slot
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcUpdateGeometryBuffer function marks the buffer view bound to the specified buffer type and slot (type and slot argument) of a geometry (geometry argument) as modified.</p>
<p>If a data buffer is changed by the application, the rtcUpdateGeometryBuffer call must be invoked for that buffer. Each buffer view assigned to a buffer slot is initially marked as modified, thus this function needs to be called only when doing buffer modifications after the first rtcCommitScene.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewGeometry], [rtcCommitScene]</p>
