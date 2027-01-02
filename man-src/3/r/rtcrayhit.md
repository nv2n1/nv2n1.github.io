---
title: "RTCRayHit(3)"
name: "rtcrayhit"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcrayhit/"
description: "RTCRayHit – The RTCRayHit structure is used as input for the rtcIntersect-type functions and stores the ray to intersect and some hit fields that hold the intersection result afterwards."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>RTCRayHit - combined single ray/hit structure
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore_ray.h&gt;
struct RTCORE_ALIGN(16) RTCRayHit
{
  struct RTCRay ray;
  struct RTCHit hit;
};
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The RTCRayHit structure is used as input for the rtcIntersect-type functions and stores the ray to intersect and some hit fields that hold the intersection result afterwards.</p>
<p>The embree4/rtcore_ray.h header additionally defines the same ray/hit structure in structure of array (SOA) layout for API functions accepting ray packets of size 4 (RTCRayHit4 type), size 8 (RTCRayHit8 type), and size 16 (RTCRayHit16 type). The header additionally defines an RTCRayHitNt template to generate ray/hit packets of an arbitrary compile-time size.</p> <h3>EXIT STATUS</h3> <h3>SEE ALSO</h3>
<p>[RTCRay], [RTCHit]</p>
