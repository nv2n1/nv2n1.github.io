---
title: "rtcGetSceneBounds(3)"
name: "rtcgetscenebounds"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetscenebounds/"
description: "rtcGetSceneBounds – The rtcGetSceneBounds function queries the axis-aligned bounding box of the specified scene (scene argument) and stores that bounding box to the provided destination pointer..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetSceneBounds - returns the axis-aligned bounding box of the scene
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
struct RTCORE_ALIGN(16) RTCBounds
{
  float lower_x, lower_y, lower_z, align0;
  float upper_x, upper_y, upper_z, align1;
};
void rtcGetSceneBounds(
  RTCScene scene,
  struct RTCBounds* bounds_o
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetSceneBounds function queries the axis-aligned bounding box of the specified scene (scene argument) and stores that bounding box to the provided destination pointer (bounds_o argument). The stored bounding box consists of lower and upper bounds for the x, y, and z dimensions as specified by the RTCBounds structure.</p>
<p>The provided destination pointer must be aligned to 16 bytes. The function may be invoked only after committing the scene; otherwise the result is undefined.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetSceneLinearBounds], [rtcCommitScene], [rtcJoinCommitScene]</p>
