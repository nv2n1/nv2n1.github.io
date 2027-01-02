---
title: "rtcGetSYCLDeviceFunctionPointer(3)"
name: "rtcgetsycldevicefunctionpointer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetsycldevicefunctionpointer/"
description: "rtcGetSYCLDeviceFunctionPointer – This function returns a device side function pointer for some function F."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetSYCLDeviceFunctionPointer - obtains a device side
  function pointer for some SYCL function
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
template&lt;auto F&gt;
inline decltype(F) rtcGetSYCLDeviceFunctionPointer(sycl::queue&amp; queue);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function returns a device side function pointer for some function F. This function F must be defined using the RTC_SYCL_INDIRECTLY_CALLABLE attribute, e.g.:</p>
<dl> 
 
<dd> <pre>RTC_SYCL_INDIRECTLY_CALLABLE void filter(
  const RTCFilterFunctionNArguments* args) { ... }
RTCFilterFunctionN fptr = rtcGetSYCLDeviceFunctionPointer&lt;filter&gt;(queue);
    </pre> </dd>
</dl>
<p>Such a device side function pointers of some filter callbacks can get assigned to a geometry using the rtcSetGeometryIntersectFilterFunction and rtcSetGeometryOccludedFilterFunction API functions.</p>
<p>Further, device side function pointers for user geometry callbacks can be assigned to geometries using the rtcSetGeometryIntersectFunction and rtcSetGeometryOccludedFunction API calls.</p>
<p>These geometry versions of the callback functions are disabled in SYCL by default, and we recommend not using them for performance reasons.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSetGeometryIntersectFunction], [rtcSetGeometryOccludedFunction], [rtcSetGeometryIntersectFilterFunction], [rtcSetGeometryOccludedFilterFunction]</p>
