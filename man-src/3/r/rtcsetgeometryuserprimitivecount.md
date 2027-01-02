---
title: "rtcSetGeometryUserPrimitiveCount(3)"
name: "rtcsetgeometryuserprimitivecount"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometryuserprimitivecount/"
description: "rtcSetGeometryUserPrimitiveCount – The rtcSetGeometryUserPrimitiveCount function sets the number of user-defined primitives (userPrimitiveCount parameter) of the specified user-defined geometry (geometry parameter)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometryUserPrimitiveCount - sets the number of primitives
  of a user-defined geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometryUserPrimitiveCount(
  RTCGeometry geometry,
  unsigned int userPrimitiveCount
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetGeometryUserPrimitiveCount function sets the number of user-defined primitives (userPrimitiveCount parameter) of the specified user-defined geometry (geometry parameter).</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[RTC_GEOMETRY_TYPE_USER]</p>
