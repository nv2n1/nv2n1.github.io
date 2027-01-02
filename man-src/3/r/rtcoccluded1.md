---
title: "rtcOccluded1(3)"
name: "rtcoccluded1"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcoccluded1/"
description: "rtcOccluded1 – The rtcOccluded1 function checks for a single ray (ray argument) whether there is any hit with the scene (scene argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcOccluded1 - finds any hit for a single ray
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcOccluded1(
  RTCScene scene,
  struct RTCRay* ray,
  struct RTCOccludedArguments* args = NULL
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcOccluded1 function checks for a single ray (ray argument) whether there is any hit with the scene (scene argument). The passed optional arguments struct (args argument) can get used for advanced use cases, see section [rtcInitOccludedArguments] for more details.</p>
<p>To trace a ray, the user must initialize the ray origin (org ray member), ray direction (dir ray member), ray segment (tnear, tfar ray members), ray mask (mask ray member), and must set the ray flags to 0 (flags ray member). The ray time (time ray member) must be initialized to a value in the range [0, 1]. The ray segment must be in the range [0, ∞], thus ranges that start behind the ray origin are not valid, but ranges can reach to infinity. See Section [RTCRay] for the ray layout description.</p>
<p>When no intersection is found, the ray data is not updated. In case a hit was found, the tfar component of the ray is set to -inf.</p>
<p>The implementation makes no guarantees that primitives whose hit distance is exactly at (or very close to) tnear or tfar are hit or missed. If you want to exclude intersections at tnear just pass a slightly enlarged tnear, and if you want to include intersections at tfar pass a slightly enlarged tfar.</p>
<dl> 
 

</dl>
<p>The ray must be aligned to 16 bytes.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcIntersect1], [rtcOccluded4/8/16], [RTCRay], [rtcInitOccludedArguments]</p>
