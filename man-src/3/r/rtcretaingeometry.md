---
title: "rtcRetainGeometry(3)"
name: "rtcretaingeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcretaingeometry/"
description: "rtcRetainGeometry – Geometry objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcRetainGeometry - increments the geometry reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcRetainGeometry(RTCGeometry geometry);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Geometry objects are reference counted. The rtcRetainGeometry function increments the reference count of the passed geometry object (geometry argument). This function together with rtcReleaseGeometry allows to use the internal reference counting in a C++ wrapper class to handle the ownership of the object.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewGeometry], [rtcReleaseGeometry]</p>
