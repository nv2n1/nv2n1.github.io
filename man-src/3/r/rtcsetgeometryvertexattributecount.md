---
title: "rtcSetGeometryVertexAttributeCount(3)"
name: "rtcsetgeometryvertexattributecount"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometryvertexattributecount/"
description: "rtcSetGeometryVertexAttributeCount – The rtcSetGeometryVertexAttributeCount function sets the number of slots (vertexAttributeCount parameter) for vertex attribute buffers (RTC_BUFFER_TYPE_VERTEX_ATTRIBUTE) that..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometryVertexAttributeCount - sets the number of vertex
  attributes of the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometryVertexAttributeCount(
  RTCGeometry geometry,
  unsigned int vertexAttributeCount
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetGeometryVertexAttributeCount function sets the number of slots (vertexAttributeCount parameter) for vertex attribute buffers (RTC_BUFFER_TYPE_VERTEX_ATTRIBUTE) that can be used for the specified geometry (geometry parameter).</p>
<p>This function is supported only for triangle meshes (RTC_GEOMETRY_TYPE_TRIANGLE), quad meshes (RTC_GEOMETRY_TYPE_QUAD), curves (RTC_GEOMETRY_TYPE_CURVE), points (RTC_GEOMETRY_TYPE_POINT), and subdivision geometries (RTC_GEOMETRY_TYPE_SUBDIVISION).</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewGeometry], [RTCBufferType]</p>
