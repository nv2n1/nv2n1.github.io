---
title: "rtcGetGeometryTransform(3)"
name: "rtcgetgeometrytransform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometrytransform/"
description: "rtcGetGeometryTransform – The rtcGetGeometryTransform function returns the interpolated local to world transformation (xfm parameter) of an instance geometry (geometry parameter) for a particular time..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryTransform - returns the interpolated instance
  transformation for the specified time
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcGetGeometryTransform(
  RTCGeometry geometry,
  float time,
  enum RTCFormat format,
  void* xfm
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryTransform function returns the interpolated local to world transformation (xfm parameter) of an instance geometry (geometry parameter) for a particular time (time parameter in range [0, 1]) in the specified format (format parameter).</p>
<p>Possible formats for the returned matrix are:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT3X4_ROW_MAJOR: The 3×4 float matrix is laid out in row-major form.</dd> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT3X4_COLUMN_MAJOR: The 3×4 float matrix is laid out in column-major form.</dd> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT4X4_COLUMN_MAJOR: The 3×4 float matrix is laid out in column-major form as a 4×4 homogeneous matrix with last row equal to (0, 0, 0, 1).</dd>
</dl>
<p>This function is supposed to be used during rendering, but only supported on the CPU and not inside SYCL kernels on the GPU. Inside a SYCL kernel the rtcGetGeometryTransformFromScene function has to get used.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[RTC_GEOMETRY_TYPE_INSTANCE], [rtcSetGeometryTransform], [rtcGetGeometryTransformFromScene]</p>
