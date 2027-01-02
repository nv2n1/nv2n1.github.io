---
title: "rtcTraversableOccluded4(3)"
name: "rtctraversableoccluded4"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtctraversableoccluded4/"
description: "rtcTraversableOccluded4 – The rtcTraversableOccluded4/8/16 functions are equivalent to rtcOccluded4/8/16 but take a traversable object (traversable argument) instead of a scene object."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcTraversableOccluded4/8/16 - finds any hits for a ray packet
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcTraversableOccluded4(
  const int* valid,
  RTCTraversable traversable,
  struct RTCRay4* ray,
  struct RTCOccludedArguments* args = NULL
);
void rtcTraversableOccluded8(
  const int* valid,
  RTCTraversable traversable,
  struct RTCRay8* ray,
  struct RTCOccludedArguments* args = NULL
);
void rtcTraversableOccluded16(
  const int* valid,
  RTCTraversable traversable,
  struct RTCRay16* ray,
  struct RTCOccludedArguments* args = NULL
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcTraversableOccluded4/8/16 functions are equivalent to rtcOccluded4/8/16 but take a traversable object (traversable argument) instead of a scene object.</p>
<p>For more details, refer to the documentation of rtcOccluded4/8/16.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcOccluded4/8/16], [rtcGetSceneTraversable]</p>
