---
title: "rtcReleaseGeometry(3)"
name: "rtcreleasegeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcreleasegeometry/"
description: "rtcReleaseGeometry – Geometry objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcReleaseGeometry - decrements the geometry reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcReleaseGeometry(RTCGeometry geometry);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Geometry objects are reference counted. The rtcReleaseGeometry function decrements the reference count of the passed geometry object (geometry argument). When the reference count falls to 0, the geometry gets destroyed.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewGeometry], [rtcRetainGeometry]</p>
