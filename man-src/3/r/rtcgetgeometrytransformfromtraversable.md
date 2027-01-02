---
title: "rtcGetGeometryTransformFromTraversable(3)"
name: "rtcgetgeometrytransformfromtraversable"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometrytransformfromtraversable/"
description: "rtcGetGeometryTransformFromTraversable – The rtcGetGeometryTransformFromTraversable function is equivalent to rtcGetGeometryTransformFromScene but takes traversable object (traversable argument) instead of a scene..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryTransformFromTraversable - returns the interpolated instance
  transformation for the specified time
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcGetGeometryTransformFromTraversable(
  RTCTraversable traversable,
  unsigned int geomID,
  float time,
  enum RTCFormat format,
  void* xfm
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryTransformFromTraversable function is equivalent to rtcGetGeometryTransformFromScene but takes traversable object (traversable argument) instead of a scene object. Using this method is optional on CPU but it is required for SYCL.</p>
<p>For more details, refer to the documentation of rtcGetGeometryTransformFromScene.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetGeometryTransformFromScene], [rtcGetSceneTraversable]</p>
