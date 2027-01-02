---
title: "rtcRetainDevice(3)"
name: "rtcretaindevice"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcretaindevice/"
description: "rtcRetainDevice – Device objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcRetainDevice - increments the device reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcRetainDevice(RTCDevice device);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Device objects are reference counted. The rtcRetainDevice function increments the reference count of the passed device object (device argument). This function together with rtcReleaseDevice allows to use the internal reference counting in a C++ wrapper class to manage the ownership of the object.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewDevice], [rtcReleaseDevice]</p>
