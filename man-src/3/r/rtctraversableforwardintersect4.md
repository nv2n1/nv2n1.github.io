---
title: "rtcTraversableForwardIntersect4(3)"
name: "rtctraversableforwardintersect4"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtctraversableforwardintersect4/"
description: "rtcTraversableForwardIntersect4 – The rtcTraversableForwardIntersect4/8/16/Ex functions are equivalent to rtcForwardIntersect4/8/16/Ex but take a traversable object (traversable argument) instead of a scene object."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcTraversableForwardIntersect4/8/16/Ex - forwards a ray packet to new scene
  from user geometry callback
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcTraversableForwardIntersect4(
  void int* valid,
  const struct RTCIntersectFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay4* ray,
  unsigned int instID
);
void rtcTraversableForwardIntersect8(
  void int* valid,
  const struct RTCIntersectFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay8* ray,
  unsigned int instID
);
void rtcTraversableForwardIntersect16(
  void int* valid,
  const struct RTCIntersectFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay16* ray,
  unsigned int instID,
  unsigned int instPrimID
);
void rtcTraversableForwardIntersect4Ex(
  void int* valid,
  const struct RTCIntersectFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay4* ray,
  unsigned int instID,
  unsigned int instPrimID
);
void rtcTraversableForwardIntersect8Ex(
  void int* valid,
  const struct RTCIntersectFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay8* ray,
  unsigned int instID,
  unsigned int instPrimID
);
void rtcTraversableForwardIntersect16Ex(
  void int* valid,
  const struct RTCIntersectFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay16* ray,
  unsigned int instID,
  unsigned int instPrimID
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcTraversableForwardIntersect4/8/16/Ex functions are equivalent to rtcForwardIntersect4/8/16/Ex but take a traversable object (traversable argument) instead of a scene object.</p>
<p>For more details, refer to the documentation of rtcForwardIntersect4/8/16/Ex.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcForwardIntersect4/8/16/Ex], [rtcGetSceneTraversable]</p>
