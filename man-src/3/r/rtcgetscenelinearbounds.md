---
title: "rtcGetSceneLinearBounds(3)"
name: "rtcgetscenelinearbounds"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetscenelinearbounds/"
description: "rtcGetSceneLinearBounds – The rtcGetSceneLinearBounds function queries the linear bounds of the specified scene (scene argument) and stores them to the provided destination pointer (bounds_o argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetSceneLinearBounds - returns the linear bounds of the scene
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
struct RTCORE_ALIGN(16) RTCLinearBounds
{
  RTCBounds bounds0;
  RTCBounds bounds1;
};
void rtcGetSceneLinearBounds(
  RTCScene scene,
  struct RTCLinearBounds* bounds_o
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetSceneLinearBounds function queries the linear bounds of the specified scene (scene argument) and stores them to the provided destination pointer (bounds_o argument). The stored linear bounds consist of bounding boxes for time 0 (bounds0 member) and time 1 (bounds1 member) as specified by the RTCLinearBounds structure. Linearly interpolating these bounds to a specific time t yields bounds for the geometry at that time.</p>
<p>The provided destination pointer must be aligned to 16 bytes. The function may be called only after committing the scene, otherwise the result is undefined.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetSceneBounds], [rtcCommitScene], [rtcJoinCommitScene]</p>
