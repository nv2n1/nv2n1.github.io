---
title: "rtcGetGeometryUserData(3)"
name: "rtcgetgeometryuserdata"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometryuserdata/"
description: "rtcGetGeometryUserData – The rtcGetGeometryUserData function queries the user data pointer previously set with rtcSetGeometryUserData."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryUserData - returns the user data pointer
  of the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void* rtcGetGeometryUserData(RTCGeometry geometry);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryUserData function queries the user data pointer previously set with rtcSetGeometryUserData. When rtcSetGeometryUserData was not called yet, NULL is returned.</p>
<p>This function is supposed to be used during rendering, but only supported on the CPU and not inside SYCL kernels on the GPU. Inside a SYCL kernel the rtcGetGeometryUserDataFromScene function has to get used.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSetGeometryUserData], [rtcGetGeometryUserDataFromScene]</p>
