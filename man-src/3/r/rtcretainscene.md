---
title: "rtcRetainScene(3)"
name: "rtcretainscene"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcretainscene/"
description: "rtcRetainScene – Scene objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcRetainScene - increments the scene reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcRetainScene(RTCScene scene);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Scene objects are reference counted. The rtcRetainScene function increments the reference count of the passed scene object (scene argument). This function together with rtcReleaseScene allows to use the internal reference counting in a C++ wrapper class to handle the ownership of the object.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewScene], [rtcReleaseScene]</p>
