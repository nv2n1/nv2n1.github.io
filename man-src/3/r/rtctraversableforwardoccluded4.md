---
title: "rtcTraversableForwardOccluded4(3)"
name: "rtctraversableforwardoccluded4"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtctraversableforwardoccluded4/"
description: "rtcTraversableForwardOccluded4 – The rtcTraversableForwardOccluded4/8/16/Ex functions are equivalent to rtcForwardOccluded4/8/16/Ex but take a traversable object (traversable argument) instead of a scene object."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcTraversableForwardOccluded4/8/16/Ex - forwards a ray packet to new scene
  from user geometry callback
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcTraversableForwardOccluded4(
  void int* valid,
  const struct RTCOccludedFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay4* ray,
  unsigned int instID
);
void rtcTraversableForwardOccluded8(
  void int* valid,
  const struct RTCOccludedFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay8* ray,
  unsigned int instID
);
void rtcTraversableForwardOccluded16(
  void int* valid,
  const struct RTCOccludedFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay16* ray,
  unsigned int instID
);
void rtcTraversableForwardOccluded4Ex(
  void int* valid,
  const struct RTCOccludedFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay4* ray,
  unsigned int instID,
  unsigned int instPrimID
);
void rtcTraversableForwardOccluded8Ex(
  void int* valid,
  const struct RTCOccludedFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay8* ray,
  unsigned int instID,
  unsigned int instPrimID
);
void rtcTraversableForwardOccluded16Ex(
  void int* valid,
  const struct RTCOccludedFunctionNArguments* args,
  RTCTraversable traversable,
  struct RTCRay16* ray,
  unsigned int instID,
  unsigned int instPrimID
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcTraversableForwardOccluded4/8/16/Ex functions are equivalent to rtcForwardOccluded4/8/16/Ex but take a traversable object (traversable argument) instead of a scene object.</p>
<p>For more details, refer to the documentation of rtcForwardOccluded4/8/16/Ex.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcForwardOccluded4/8/16/Ex], [rtcGetSceneTraversable]</p>
