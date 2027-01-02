---
title: "rtcGetGeometryUserDataFromScene(3)"
name: "rtcgetgeometryuserdatafromscene"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometryuserdatafromscene/"
description: "rtcGetGeometryUserDataFromScene – The rtcGetGeometryUserDataFromScene function queries the user data pointer previously set with rtcSetGeometryUserData from the geometry with index geomID from the specified..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryUserDataFromScene - returns the user data pointer
  of the geometry through the scene object
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void* rtcGetGeometryUserDataFromScene(RTCScene scene, unsigned int geomID);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryUserDataFromScene function queries the user data pointer previously set with rtcSetGeometryUserData from the geometry with index geomID from the specified scene scene. When rtcSetGeometryUserData was not called yet, NULL is returned.</p>
<p>In contrast to the rtcGetGeometryUserData function, the rtcGetGeometryUserDataFromScene function an get used during rendering inside a SYCL kernel.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSetGeometryUserData], [rtcGetGeometryUserData]</p>
