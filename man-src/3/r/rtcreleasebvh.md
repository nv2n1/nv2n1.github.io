---
title: "rtcReleaseBVH(3)"
name: "rtcreleasebvh"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcreleasebvh/"
description: "rtcReleaseBVH – BVH objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcReleaseBVH - decrements the BVH reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcReleaseBVH(RTCBVH bvh);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>BVH objects are reference counted. The rtcReleaseBVH function decrements the reference count of the passed BVH object (bvh argument). When the reference count falls to 0, the BVH gets destroyed.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewBVH], [rtcRetainBVH]</p>
