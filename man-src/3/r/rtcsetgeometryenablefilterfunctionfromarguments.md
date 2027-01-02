---
title: "rtcSetGeometryEnableFilterFunctionFromArguments(3)"
name: "rtcsetgeometryenablefilterfunctionfromarguments"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometryenablefilterfunctionfromarguments/"
description: "rtcSetGeometryEnableFilterFunctionFromArguments – This function enables invokation the filter function passed through RTCIntersectArguments or RTCOccludedArguments to the intersect and occluded queries."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometryEnableFilterFunctionFromArguments - enables
  argument filter functions for the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometryEnableFilterFunctionFromArguments(
   RTCGeometry geometry, bool enable);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function enables invokation the filter function passed through RTCIntersectArguments or RTCOccludedArguments to the intersect and occluded queries. If enable is true the argument filter function invokation is enabled for the geometry or disabled otherwise. By default the invokation of the argument filter function is disabled for some geometry.</p>
<p>The argument filter function invokation can also get enforced for each geometry by using the RTC_RAY_QUERY_FLAG_INVOKE_ARGUMENT_FILTER ray query flag that can get passed to rtcIntersect and rtcOccluded functions. See Section [rtcInitIntersectArguments] and [rtcInitOccludedArguments] for more details.</p>
<p>In order to use the argument filter function for some scene, that feature additionally has to get enabled using the RTC_SCENE_FLAG_FILTER_FUNCTION_IN_ARGUMENTS scene flag. See Section [rtcSetSceneFlags] for more details.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can get queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcInitIntersectArguments], [rtcInitOccludedArguments], [rtcSetSceneFlags]</p>
