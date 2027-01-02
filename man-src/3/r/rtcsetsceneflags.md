---
title: "rtcSetSceneFlags(3)"
name: "rtcsetsceneflags"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetsceneflags/"
description: "rtcSetSceneFlags – The rtcSetSceneFlags function sets the scene flags (flags argument) for the specified scene (scene argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetSceneFlags - sets the flags for the scene
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
enum RTCSceneFlags
{
  RTC_SCENE_FLAG_NONE                    = 0,
  RTC_SCENE_FLAG_DYNAMIC                 = (1 &lt;&lt; 0),
  RTC_SCENE_FLAG_COMPACT                 = (1 &lt;&lt; 1),
  RTC_SCENE_FLAG_ROBUST                  = (1 &lt;&lt; 2),
  RTC_SCENE_FLAG_FILTER_FUNCTION_IN_ARGUMENTS = (1 &lt;&lt; 3)
};
void rtcSetSceneFlags(RTCScene scene, enum RTCSceneFlags flags);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetSceneFlags function sets the scene flags (flags argument) for the specified scene (scene argument). Possible scene flags are:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_SCENE_FLAG_NONE: No flags set.</dd> 
<dt>•</dt> 
<dd>RTC_SCENE_FLAG_DYNAMIC: Provides better build performance for dynamic scenes (but also higher memory consumption).</dd> 
<dt>•</dt> 
<dd>RTC_SCENE_FLAG_COMPACT: Uses compact acceleration structures and avoids algorithms that consume much memory.</dd> 
<dt>•</dt> 
<dd>RTC_SCENE_FLAG_ROBUST: Uses acceleration structures that allow for robust traversal, and avoids optimizations that reduce arithmetic accuracy. This mode is typically used for avoiding artifacts caused by rays shooting through edges of neighboring primitives.</dd> 
<dt>•</dt> 
<dd>RTC_SCENE_FLAG_FILTER_FUNCTION_IN_ARGUMENTS: Enables scene support for filter functions passed as argument to the traversal functions. See Section [rtcInitIntersectArguments] and [rtcInitOccludedArguments] for more details.</dd>
</dl>
<p>Multiple flags can be enabled using an or operation, e.g. RTC_SCENE_FLAG_COMPACT | RTC_SCENE_FLAG_ROBUST.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetSceneFlags]</p>
