---
title: "RTCRayN(3)"
name: "rtcrayn"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcrayn/"
description: "RTCRayN – When the ray packet size is not known at compile time (e.g. when Embree returns a ray packet in the RTCFilterFuncN callback function), Embree uses the RTCRayN type for ray packets."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>RTCRayN - ray packet of runtime size
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore_ray.h&gt;
struct RTCRayN;
float&amp; RTCRayN_org_x(RTCRayN* ray, unsigned int N, unsigned int i);
float&amp; RTCRayN_org_y(RTCRayN* ray, unsigned int N, unsigned int i);
float&amp; RTCRayN_org_z(RTCRayN* ray, unsigned int N, unsigned int i);
float&amp; RTCRayN_tnear(RTCRayN* ray, unsigned int N, unsigned int i);
float&amp; RTCRayN_dir_x(RTCRayN* ray, unsigned int N, unsigned int i);
float&amp; RTCRayN_dir_y(RTCRayN* ray, unsigned int N, unsigned int i);
float&amp; RTCRayN_dir_z(RTCRayN* ray, unsigned int N, unsigned int i);
float&amp; RTCRayN_time (RTCRayN* ray, unsigned int N, unsigned int i);
float&amp;        RTCRayN_tfar (RTCRayN* ray, unsigned int N, unsigned int i);
unsigned int&amp; RTCRayN_mask (RTCRayN* ray, unsigned int N, unsigned int i);
unsigned int&amp; RTCRayN_id   (RTCRayN* ray, unsigned int N, unsigned int i);
unsigned int&amp; RTCRayN_flags(RTCRayN* ray, unsigned int N, unsigned int i);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>When the ray packet size is not known at compile time (e.g. when Embree returns a ray packet in the RTCFilterFuncN callback function), Embree uses the RTCRayN type for ray packets. These ray packets can only have sizes of 1, 4, 8, or 16. No other packet size will be used.</p>
<p>You can either implement different special code paths for each of these possible packet sizes and cast the ray to the appropriate ray packet type, or implement one general code path that uses the RTCRayN_XXX helper functions to access the ray packet components.</p>
<p>These helper functions get a pointer to the ray packet (ray argument), the packet size (N argument), and returns a reference to a component (e.g. x-component of origin) of the the i-th ray of the packet (i argument).</p> <h3>EXIT STATUS</h3> <h3>SEE ALSO</h3>
<p>[RTCHitN]</p>
