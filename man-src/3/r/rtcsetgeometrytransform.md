---
title: "rtcSetGeometryTransform(3)"
name: "rtcsetgeometrytransform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometrytransform/"
description: "rtcSetGeometryTransform – The rtcSetGeometryTransform function sets the local-to-world affine transformation (xfm parameter) of an instance geometry (geometry parameter) for a particular time step..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometryTransform - sets the transformation for a particular
  time step of an instance geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometryTransform(
  RTCGeometry geometry,
  unsigned int timeStep,
  enum RTCFormat format,
  const float* xfm
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetGeometryTransform function sets the local-to-world affine transformation (xfm parameter) of an instance geometry (geometry parameter) for a particular time step (timeStep parameter). The transformation is specified as a 3×4 matrix (3×3 linear transformation plus translation), for which the following formats (format parameter) are supported:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT3X4_ROW_MAJOR: The 3×4 float matrix is laid out in row-major form.</dd> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT3X4_COLUMN_MAJOR: The 3×4 float matrix is laid out in column-major form.</dd> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT4X4_COLUMN_MAJOR: The 3×4 float matrix is laid out in column-major form as a 4×4 homogeneous matrix with the last row being equal to (0, 0, 0, 1).</dd>
</dl> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[RTC_GEOMETRY_TYPE_INSTANCE]</p>
