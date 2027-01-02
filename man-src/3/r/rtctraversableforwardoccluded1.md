---
title: "rtcTraversableForwardOccluded1(3)"
name: "rtctraversableforwardoccluded1"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtctraversableforwardoccluded1/"
description: "rtcTraversableForwardOccluded1 – The rtcTraversalbeForwardOccluded1 and rtcTraversableForwardOccluded1Ex functions are equivalent to rtcForwardOccluded1 and rtcForwardOccluded1Ex respectively but take a..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcTraversableForwardOccluded1/Ex - forwards a single ray to new scene
  from user geometry callback
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcTraversableForwardOccluded1(
  const struct RTCOccludedFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay* ray,
  unsigned int instID
);
void rtcTraversableForwardOccluded1Ex(
  const struct RTCOccludedFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay* ray,
  unsigned int instID,
  unsigned int instPrimID,
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcTraversalbeForwardOccluded1 and rtcTraversableForwardOccluded1Ex functions are equivalent to rtcForwardOccluded1 and rtcForwardOccluded1Ex respectively but take a traversable object (traversable argument) instead of a scene object.</p>
<p>For more details, refer to the documentation of rtcForwardOccluded1/Ex.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcForwardOccluded1], [rtcGetSceneTraversable]</p>
