---
title: "rtcInitRayQueryContext(3)"
name: "rtcinitrayquerycontext"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcinitrayquerycontext/"
description: "rtcInitRayQueryContext – The rtcInitRayQueryContext function initializes the intersection context to default values and should be called to initialize every ray query context."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcInitRayQueryContext - initializes the ray query context
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
struct RTCRayQueryContext
{
  #if RTC_MAX_INSTANCE_LEVEL_COUNT &gt; 1
    unsigned int instStackSize;
  #endif
  
  unsigned int instID[RTC_MAX_INSTANCE_LEVEL_COUNT];
};
void rtcInitRayQueryContext(
  struct RTCRayQueryContext* context
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcInitRayQueryContext function initializes the intersection context to default values and should be called to initialize every ray query context.</p>
<p>It is guaranteed that the pointer to the ray query context (RTCRayQueryContext type) is passed to the registered callback functions. This way it is possible to attach arbitrary data to the end of the ray query context, such as a per-ray payload.</p>
<p>Inside the user geometry callback the ray query context can get used to access the instID stack to know which instance the user geometry object resides.</p>
<p>If not ray query context is specified when tracing a ray, a default context is used.</p> <h3>EXIT STATUS</h3>
<p>No error code is set by this function.</p> <h3>SEE ALSO</h3>
<p>[rtcIntersect1], [rtcIntersect4/8/16], [rtcOccluded1], [rtcOccluded4/8/16]</p>
