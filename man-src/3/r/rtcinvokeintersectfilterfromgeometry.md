---
title: "rtcInvokeIntersectFilterFromGeometry(3)"
name: "rtcinvokeintersectfilterfromgeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcinvokeintersectfilterfromgeometry/"
description: "rtcInvokeIntersectFilterFromGeometry – The rtcInvokeIntersectFilterFromGeometry function can be called inside an RTCIntersectFunctionN user geometry callback function to invoke the intersection filter registered to..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcInvokeIntersectFilterFromGeometry - invokes the
  intersection filter function from the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcInvokeIntersectFilterFromGeometry(
  const struct RTCIntersectFunctionNArguments* args,
  const struct RTCFilterFunctionNArguments* filterArgs
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcInvokeIntersectFilterFromGeometry function can be called inside an RTCIntersectFunctionN user geometry callback function to invoke the intersection filter registered to the geometry. For this an RTCFilterFunctionNArguments structure must be created (see rtcSetGeometryIntersectFilterFunction) which basically consists of a valid mask, a hit packet to filter, the corresponding ray packet, and the packet size. After the invocation of rtcInvokeIntersectFilterFromGeometry, only rays that are still valid (valid mask set to -1) should update a hit.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcInvokeOccludedFilterFromGeometry], [rtcSetGeometryIntersectFunction]</p>
