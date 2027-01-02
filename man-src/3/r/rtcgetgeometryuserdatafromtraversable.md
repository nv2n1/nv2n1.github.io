---
title: "rtcGetGeometryUserDataFromTraversable(3)"
name: "rtcgetgeometryuserdatafromtraversable"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometryuserdatafromtraversable/"
description: "rtcGetGeometryUserDataFromTraversable – The rtcGetGeometryUserDataFromTraversable function is equivalent to rtcGetGeometryUserDataFromScene but takes traversable object (traversable argument) instead of a scene object."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryUserDataFromTraversable - returns the user data pointer
  of the geometry through the scene object
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void* rtcGetGeometryUserDataFromTraversable(
    RTCTraversable traversable,
    unsigned int geomID);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryUserDataFromTraversable function is equivalent to rtcGetGeometryUserDataFromScene but takes traversable object (traversable argument) instead of a scene object. Using this method is optional on CPU but it is required for SYCL.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetGeometryUserDataFromScene], [rtcGetSceneTraversable]</p>
