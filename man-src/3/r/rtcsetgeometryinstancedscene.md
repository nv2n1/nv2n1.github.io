---
title: "rtcSetGeometryInstancedScene(3)"
name: "rtcsetgeometryinstancedscene"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometryinstancedscene/"
description: "rtcSetGeometryInstancedScene – The rtcSetGeometryInstancedScene function sets the instanced scene (scene argument) of the specified instance geometry (geometry argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometryInstancedScene - sets the instanced scene of
  an instance geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometryInstancedScene(
  RTCGeometry geometry,
  RTCScene scene
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetGeometryInstancedScene function sets the instanced scene (scene argument) of the specified instance geometry (geometry argument).</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[RTC_GEOMETRY_TYPE_INSTANCE], [rtcSetGeometryTransform]</p>
