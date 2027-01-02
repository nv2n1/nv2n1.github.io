---
title: "RTCHitN(3)"
name: "rtchitn"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtchitn/"
description: "RTCHitN – When the hit packet size is not known at compile time (e.g. when Embree returns a hit packet in the RTCFilterFuncN callback function), Embree uses the RTCHitN type for hit packets."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>RTCHitN - hit packet of runtime size
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
struct HitN;
float&amp; RTCHitN_Ng_x(RTCHitN* hit, unsigned int N, unsigned int i);
float&amp; RTCHitN_Ng_y(RTCHitN* hit, unsigned int N, unsigned int i);
float&amp; RTCHitN_Ng_z(RTCHitN* hit, unsigned int N, unsigned int i);
float&amp; RTCHitN_u(RTCHitN* hit, unsigned int N, unsigned int i);
float&amp; RTCHitN_v(RTCHitN* hit, unsigned int N, unsigned int i);
unsigned&amp; RTCHitN_primID(RTCHitN* hit, unsigned int N, unsigned int i);
unsigned&amp; RTCHitN_geomID(RTCHitN* hit, unsigned int N, unsigned int i);
unsigned&amp; RTCHitN_instID(RTCHitN* hit, unsigned int N, unsigned int i, unsigned int level);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>When the hit packet size is not known at compile time (e.g. when Embree returns a hit packet in the RTCFilterFuncN callback function), Embree uses the RTCHitN type for hit packets. These hit packets can only have sizes of 1, 4, 8, or 16. No other packet size will be used.</p>
<p>You can either implement different special code paths for each of these possible packet sizes and cast the hit to the appropriate hit packet type, or implement one general code path that uses the RTCHitN_XXX helper functions to access hit packet components.</p>
<p>These helper functions get a pointer to the hit packet (hit argument), the packet size (N argument), and returns a reference to a component (e.g. x component of Ng) of the the i-th hit of the packet (i argument).</p> <h3>EXIT STATUS</h3> <h3>SEE ALSO</h3>
<p>[RTCRayN]</p>
