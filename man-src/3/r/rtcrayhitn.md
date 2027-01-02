---
title: "RTCRayHitN(3)"
name: "rtcrayhitn"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcrayhitn/"
description: "RTCRayHitN – When the packet size of a ray/hit structure is not known at compile time (e.g. when Embree returns a ray/hit packet in the RTCIntersectFunctionN callback function), Embree uses..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>RTCRayHitN - combined ray/hit packet of runtime size
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore_ray.h&gt;
struct RTCRayHitN;
struct RTCRayN* RTCRayHitN_RayN(struct RTCRayHitN* rayhit, unsigned int N);
struct RTCHitN* RTCRayHitN_HitN(struct RTCRayHitN* rayhit, unsigned int N);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>When the packet size of a ray/hit structure is not known at compile time (e.g. when Embree returns a ray/hit packet in the RTCIntersectFunctionN callback function), Embree uses the RTCRayHitN type for ray packets. These ray/hit packets can only have sizes of 1, 4, 8, or 16. No other packet size will be used.</p>
<p>You can either implement different special code paths for each of these possible packet sizes and cast the ray/hit to the appropriate ray/hit packet type, or extract the RTCRayN and RTCHitN components using the rtcGetRayN and rtcGetHitN helper functions and use the RTCRayN_XXX and RTCHitN_XXX functions to access the ray and hit parts of the structure.</p> <h3>EXIT STATUS</h3> <h3>SEE ALSO</h3>
<p>[RTCHitN]</p>
