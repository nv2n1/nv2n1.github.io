---
title: "rtcGetSceneFlags(3)"
name: "rtcgetsceneflags"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetsceneflags/"
description: "rtcGetSceneFlags – Queries the flags of a scene."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetSceneFlags - returns the flags of the scene
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
enum RTCSceneFlags rtcGetSceneFlags(RTCScene scene);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Queries the flags of a scene. This function can be useful when setting individual flags, e.g. to just set the robust mode without changing other flags the following way:</p>
<dl> 
 
<dd> <pre>RTCSceneFlags flags = rtcGetSceneFlags(scene);
rtcSetSceneFlags(scene, RTC_SCENE_FLAG_ROBUST | flags);
    </pre> </dd>
</dl> <h3>EXIT STATUS</h3>
<p>On failure RTC_SCENE_FLAG_NONE is returned and an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSetSceneFlags]</p>
