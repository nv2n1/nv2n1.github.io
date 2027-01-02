---
title: "rtcReleaseBuffer(3)"
name: "rtcreleasebuffer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcreleasebuffer/"
description: "rtcReleaseBuffer – Buffer objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcReleaseBuffer - decrements the buffer reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcReleaseBuffer(RTCBuffer buffer);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Buffer objects are reference counted. The rtcReleaseBuffer function decrements the reference count of the passed buffer object (buffer argument). When the reference count falls to 0, the buffer gets destroyed.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewBuffer], [rtcRetainBuffer]</p>
