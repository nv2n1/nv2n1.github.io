---
title: "rtcGetSceneTraversable(3)"
name: "rtcgetscenetraversable"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetscenetraversable/"
description: "rtcGetSceneTraversable – The rtcGetSceneTraversable function returns a read-only handle to a RTCScene object (scene argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetSceneTraversable - gets a read-only hand to a RTCScene object
  that is also valid on a SYCL device and can be used for ray queries.
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCTraversable rtcGetSceneTraversable(RTCScene scene);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetSceneTraversable function returns a read-only handle to a RTCScene object (scene argument). Traversable objects are used for ray queries on a SYCL device.</p>
<p>Traversable objects can also be used in host/CPU code and Embree provides other API calls such as the rtcTraversablePointQuery to help write portable code compatible with CPU and SYCL device execution.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcTraversableIntersect1]</p>
