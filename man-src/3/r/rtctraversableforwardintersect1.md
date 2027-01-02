---
title: "rtcTraversableForwardIntersect1(3)"
name: "rtctraversableforwardintersect1"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtctraversableforwardintersect1/"
description: "rtcTraversableForwardIntersect1 – The rtcTraversalbeForwardIntersect1 and rtcTraversableForwardIntersect1Ex functions are equivalent to rtcForwardIntersect1 and rtcForwardIntersect1Ex respectively but take a..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcTraversableForwardIntersect1/Ex - forwards a single ray to new scene
  from user geometry callback
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcTraversableForwardIntersect1(
  const struct RTCIntersectFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay* ray,
  unsigned int instID
);
void rtcTraversableForwardIntersect1Ex(
  const struct RTCIntersectFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay* ray,
  unsigned int instID,
  unsigned int instPrimID,
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcTraversalbeForwardIntersect1 and rtcTraversableForwardIntersect1Ex functions are equivalent to rtcForwardIntersect1 and rtcForwardIntersect1Ex respectively but take a traversable object (traversable argument) instead of a scene object.</p>
<p>For more details, refer to the documentation of rtcForwardIntersect1/Ex.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcForwardIntersect1], [rtcGetSceneTraversable]</p>
