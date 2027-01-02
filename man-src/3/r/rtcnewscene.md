---
title: "rtcNewScene(3)"
name: "rtcnewscene"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcnewscene/"
description: "rtcNewScene – This function creates a new scene bound to the specified device (device argument), and returns a handle to this scene."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcNewScene - creates a new scene
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCScene rtcNewScene(RTCDevice device);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function creates a new scene bound to the specified device (device argument), and returns a handle to this scene. The scene object is reference counted with an initial reference count of 1. The scene handle can be released using the rtcReleaseScene API call.</p> <h3>EXIT STATUS</h3>
<p>On success a scene handle is returned. On failure NULL is returned and an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcRetainScene], [rtcReleaseScene]</p>
