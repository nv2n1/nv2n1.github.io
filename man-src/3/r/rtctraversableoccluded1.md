---
title: "rtcTraversableOccluded1(3)"
name: "rtctraversableoccluded1"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtctraversableoccluded1/"
description: "rtcTraversableOccluded1 – The rtcTraversableOccluded1 function is equivalent to rtcOccluded1 but takes traversable object (traversable argument) instead of a scene object."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcTraversableOccluded1 - finds any hit for a single ray
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcTraversableOccluded1(
  RTCTraversable traversable,
  struct RTCRay* ray,
  struct RTCOccludedArguments* args = NULL
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcTraversableOccluded1 function is equivalent to rtcOccluded1 but takes traversable object (traversable argument) instead of a scene object. Using this method is optional on CPU but it is required for SYCL.</p>
<p>For more details, refer to the documentation of rtcOccluded1.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcOccluded1], [rtcGetSceneTraversable]</p>
