---
title: "rtcRetainBuffer(3)"
name: "rtcretainbuffer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcretainbuffer/"
description: "rtcRetainBuffer – Buffer objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcRetainBuffer - increments the buffer reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcRetainBuffer(RTCBuffer buffer);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Buffer objects are reference counted. The rtcRetainBuffer function increments the reference count of the passed buffer object (buffer argument). This function together with rtcReleaseBuffer allows to use the internal reference counting in a C++ wrapper class to handle the ownership of the object.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewBuffer], [rtcReleaseBuffer]</p>
