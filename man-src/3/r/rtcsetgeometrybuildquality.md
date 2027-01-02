---
title: "rtcSetGeometryBuildQuality(3)"
name: "rtcsetgeometrybuildquality"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometrybuildquality/"
description: "rtcSetGeometryBuildQuality – The rtcSetGeometryBuildQuality function sets the build quality (quality argument) for the specified geometry (geometry argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometryBuildQuality - sets the build quality for the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometryBuildQuality(
  RTCGeometry geometry,
  enum RTCBuildQuality quality
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetGeometryBuildQuality function sets the build quality (quality argument) for the specified geometry (geometry argument). The per-geometry build quality is only a hint and may be ignored. Embree currently uses the per-geometry build quality when the scene build quality is set to RTC_BUILD_QUALITY_LOW. In this mode a two-level acceleration structure is build, and geometries build a separate acceleration structure using the geometry build quality. The per-geometry build quality can be one of:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_BUILD_QUALITY_LOW: Creates lower quality data structures, e.g. for dynamic scenes.</dd> 
<dt>•</dt> 
<dd>RTC_BUILD_QUALITY_MEDIUM: Default build quality for most usages. Gives a good compromise between build and render performance.</dd> 
<dt>•</dt> 
<dd>RTC_BUILD_QUALITY_HIGH: Creates higher quality data structures for final-frame rendering. Enables a spatial split builder for certain primitive types.</dd> 
<dt>•</dt> 
<dd>RTC_BUILD_QUALITY_REFIT: Uses a BVH refitting approach when changing only the vertex buffer.</dd>
</dl> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSetSceneBuildQuality]</p>
