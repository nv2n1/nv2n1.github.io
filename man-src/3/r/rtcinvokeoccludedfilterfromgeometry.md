---
title: "rtcInvokeOccludedFilterFromGeometry(3)"
name: "rtcinvokeoccludedfilterfromgeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcinvokeoccludedfilterfromgeometry/"
description: "rtcInvokeOccludedFilterFromGeometry – The rtcInvokeOccludedFilterFromGeometry function can be called inside an RTCOccludedFunctionN user geometry callback function to invoke the occlusion filter registered to the..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcInvokeOccludedFilterFromGeometry - invokes the occlusion
  filter function from the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcInvokeOccludedFilterFromGeometry(
  const struct RTCOccludedFunctionNArguments* args,
  const struct RTCFilterFunctionNArguments* filterArgs
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcInvokeOccludedFilterFromGeometry function can be called inside an RTCOccludedFunctionN user geometry callback function to invoke the occlusion filter registered to the geometry. For this an RTCFilterFunctionNArguments structure must be created (see rtcSetGeometryIntersectFilterFunction) which basically consists of a valid mask, a hit packet to filter, the corresponding ray packet, and the packet size. After the invocation of rtcInvokeOccludedFilterFromGeometry only rays that are still valid (valid mask set to -1) should signal an occlusion.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcInvokeIntersectFilterFromGeometry], [rtcSetGeometryOccludedFunction]</p>
