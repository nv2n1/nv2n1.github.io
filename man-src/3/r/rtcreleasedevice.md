---
title: "rtcReleaseDevice(3)"
name: "rtcreleasedevice"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcreleasedevice/"
description: "rtcReleaseDevice – Device objects are reference counted."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcReleaseDevice - decrements the device reference count
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcReleaseDevice(RTCDevice device);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Device objects are reference counted. The rtcReleaseDevice function decrements the reference count of the passed device object (device argument). When the reference count falls to 0, the device gets destroyed.</p>
<p>All objects created from the device (like scenes, geometries, etc.) hold a reference to the device, thus the device will not get destroyed unless these objects are destroyed first.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewDevice], [rtcRetainDevice]</p>
