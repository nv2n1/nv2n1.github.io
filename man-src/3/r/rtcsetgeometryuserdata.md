---
title: "rtcSetGeometryUserData(3)"
name: "rtcsetgeometryuserdata"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometryuserdata/"
description: "rtcSetGeometryUserData – The rtcSetGeometryUserData function sets the user-defined data pointer (userPtr argument) for a geometry (geometry argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometryUserData - sets the user-defined data pointer of the
  geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometryUserData(RTCGeometry geometry, void* userPtr);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetGeometryUserData function sets the user-defined data pointer (userPtr argument) for a geometry (geometry argument). This user data pointer is intended to be pointing to the application’s representation of the geometry, and is passed to various callback functions. The application can use this pointer inside the callback functions to access its geometry representation.</p>
<p>The rtcGetGeometryUserData function can be used to query an already set user data pointer of a geometry.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetGeometryUserData]</p>
