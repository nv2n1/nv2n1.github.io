---
title: "rtcNewBVH(3)"
name: "rtcnewbvh"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcnewbvh/"
description: "rtcNewBVH – This function creates a new BVH object and returns a handle to this BVH."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcNewBVH - creates a new BVH object
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCBVH rtcNewBVH(RTCDevice device);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function creates a new BVH object and returns a handle to this BVH. The BVH object is reference counted with an initial reference count of 1. The handle can be released using the rtcReleaseBVH API call.</p>
<p>The BVH object can be used to build a BVH in a user-specified format over user-specified primitives. See the documentation of the rtcBuildBVH call for more details.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcRetainBVH], [rtcReleaseBVH], [rtcBuildBVH]</p>
