---
title: "rtcReleaseScene(3)"
name: "rtcreleasescene"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcreleasescene/"
description: "rtcReleaseScene – Scene objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcReleaseScene - decrements the scene reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcReleaseScene(RTCScene scene);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Scene objects are reference counted. The rtcReleaseScene function decrements the reference count of the passed scene object (scene argument). When the reference count falls to 0, the scene gets destroyed.</p>
<p>The scene holds a reference to all attached geometries, thus if the scene gets destroyed, all geometries get detached and their reference count decremented.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewScene], [rtcRetainScene]</p>
