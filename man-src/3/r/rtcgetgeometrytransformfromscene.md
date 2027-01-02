---
title: "rtcGetGeometryTransformFromScene(3)"
name: "rtcgetgeometrytransformfromscene"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometrytransformfromscene/"
description: "rtcGetGeometryTransformFromScene – The rtcGetGeometryTransformFromScene function returns the interpolated local to world transformation (xfm output parameter) of an instance geometry specified by its geometry ID..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryTransformFromScene - returns the interpolated instance
  transformation for the specified time
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcGetGeometryTransformFromScene(
  RTCScene scene,
  unsigned int geomID,
  float time,
  enum RTCFormat format,
  void* xfm
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryTransformFromScene function returns the interpolated local to world transformation (xfm output parameter) of an instance geometry specified by its geometry ID (geomID parameter) of a scene (scene parameter) for a particular time (time parameter in range [0, 1]) in the specified format (format parameter).</p>
<p>Possible formats for the returned matrix are:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT3X4_ROW_MAJOR: The 3×4 float matrix is laid out in row-major form.</dd> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT3X4_COLUMN_MAJOR: The 3×4 float matrix is laid out in column-major form.</dd> 
<dt>•</dt> 
<dd>RTC_FORMAT_FLOAT4X4_COLUMN_MAJOR: The 3×4 float matrix is laid out in column-major form as a 4×4 homogeneous matrix with last row equal to (0, 0, 0, 1).</dd>
</dl>
<p>In contrast to the rtcGetGeometryTransform function, the rtcGetGeometryTransformFromScene function can get used during rendering inside a SYCL kernel.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[RTC_GEOMETRY_TYPE_INSTANCE], [rtcSetGeometryTransform], [rtcGetGeometryTransform]</p>
