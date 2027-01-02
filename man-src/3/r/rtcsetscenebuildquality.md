---
title: "rtcSetSceneBuildQuality(3)"
name: "rtcsetscenebuildquality"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetscenebuildquality/"
description: "rtcSetSceneBuildQuality – The rtcSetSceneBuildQuality function sets the build quality (quality argument) for the specified scene (scene argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetSceneBuildQuality - sets the build quality for
  the scene
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetSceneBuildQuality(
  RTCScene scene,
  enum RTCBuildQuality quality
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetSceneBuildQuality function sets the build quality (quality argument) for the specified scene (scene argument). Possible values for the build quality are:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_BUILD_QUALITY_LOW: Create lower quality data structures, e.g. for dynamic scenes. A two-level spatial index structure is built when enabling this mode, which supports fast partial scene updates, and allows for setting a per-geometry build quality through the rtcSetGeometryBuildQuality function.</dd> 
<dt>•</dt> 
<dd>RTC_BUILD_QUALITY_MEDIUM: Default build quality for most usages. Gives a good compromise between build and render performance.</dd> 
<dt>•</dt> 
<dd>RTC_BUILD_QUALITY_HIGH: Create higher quality data structures for final-frame rendering. For certain geometry types this enables a spatial split BVH. When high quality mode is enabled, filter callbacks may be invoked multiple times for the same geometry.</dd>
</dl>
<p>Selecting a higher build quality results in better rendering performance but slower scene commit times. The default build quality for a scene is RTC_BUILD_QUALITY_MEDIUM.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSetGeometryBuildQuality]</p>
