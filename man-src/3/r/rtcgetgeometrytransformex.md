---
title: "rtcGetGeometryTransformEx(3)"
name: "rtcgetgeometrytransformex"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometrytransformex/"
description: "rtcGetGeometryTransformEx – The rtcGetGeometryTransformEx function returns the interpolated local to world transformation (xfm parameter) of the instPrimID-th instance of an instance array geometry..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryTransformEx - returns the interpolated instance
transformation for an instance of an instance array geometry for the
specified time.
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcGetGeometryTransformEx(
  RTCGeometry geometry,
  unsigned int instPrimID,
  float time,
  enum RTCFormat format,
  void* xfm
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryTransformEx function returns the interpolated local to world transformation (xfm parameter) of the instPrimID-th instance of an instance array geometry (geometry parameter) for a particular time (time parameter in range [0, 1]) in the specified format (format parameter). The function can also be used when geometry refers to a regular instance, but then the instPrimID has to be 0.</p>
<p>Possible formats for the returned matrix are:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT3X4_ROW_MAJOR: The 3×4 float matrix is laid out in row-major form.</dd> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT3X4_COLUMN_MAJOR: The 3×4 float matrix is laid out in column-major form.</dd> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT4X4_COLUMN_MAJOR: The 3×4 float matrix is laid out in column-major form as a 4×4 homogeneous matrix with last row equal to (0, 0, 0, 1).</dd>
</dl> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[RTC_GEOMETRY_TYPE_INSTANCE_ARRAY]</p>
