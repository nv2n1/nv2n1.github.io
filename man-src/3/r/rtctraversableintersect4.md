---
title: "rtcTraversableIntersect4(3)"
name: "rtctraversableintersect4"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtctraversableintersect4/"
description: "rtcTraversableIntersect4 – The rtcTraversableIntersect4/8/16 functions are equivalent to rtcIntersect4/8/16 but take a traversable object (traversable argument) instead of a scene object."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcTravesableIntersect4/8/16 - finds the closest hits for a ray packet
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcTraversableIntersect4(
  const int* valid,
  RTCTraversable traversable,
  struct RTCRayHit4* rayhit,
  struct RTCIntersectArguments* args = NULL
);
void rtcTraversableIntersect8(
  const int* valid,
  RTCTraversable traversable,
  struct RTCRayHit8* rayhit,
  struct RTCIntersectArguments* args = NULL
);
void rtcTraversableIntersect16(
  const int* valid,
  RTCTraversable traversable,
  struct RTCRayHit16* rayhit,
  struct RTCIntersectArguments* args = NULL
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcTraversableIntersect4/8/16 functions are equivalent to rtcIntersect4/8/16 but take a traversable object (traversable argument) instead of a scene object.</p>
<p>For more details, refer to the documentation of rtcIntersect4/8/16.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcIntersect4/8/16], [rtcGetSceneTraversable]</p>
