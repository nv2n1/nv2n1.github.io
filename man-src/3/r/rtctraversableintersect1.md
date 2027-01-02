---
title: "rtcTraversableIntersect1(3)"
name: "rtctraversableintersect1"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtctraversableintersect1/"
description: "rtcTraversableIntersect1 – The rtcTraversableIntersect function is equivalent to rtcIntersect1 but takes traversable object (traversable argument) instead of a scene object."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcTraversableIntersect1 - finds the closest hit for a single ray
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcTraversableIntersect1(
  RTCTraversable traversable,
  struct RTCRayHit* rayhit
  struct RTCIntersectArguments* args = NULL
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcTraversableIntersect function is equivalent to rtcIntersect1 but takes traversable object (traversable argument) instead of a scene object. Using this method is optional on CPU but it is required for SYCL.</p>
<p>For more details, refer to the documentation of rtcIntersect1.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcIntersect1], [rtcGetSceneTraversable]</p>
