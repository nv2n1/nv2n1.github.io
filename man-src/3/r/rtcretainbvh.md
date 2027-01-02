---
title: "rtcRetainBVH(3)"
name: "rtcretainbvh"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcretainbvh/"
description: "rtcRetainBVH – BVH objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcRetainBVH - increments the BVH reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcRetainBVH(RTCBVH bvh);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>BVH objects are reference counted. The rtcRetainBVH function increments the reference count of the passed BVH object (bvh argument). This function together with rtcReleaseBVH allows to use the internal reference counting in a C++ wrapper class to handle the ownership of the object.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewBVH], [rtcReleaseBVH]</p>
