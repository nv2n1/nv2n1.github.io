---
title: "rtcGetSceneDevice(3)"
name: "rtcgetscenedevice"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetscenedevice/"
description: "rtcGetSceneDevice – This function returns the device object the scene got created in."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetSceneDevice - returns the device the scene got created in
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCDevice rtcGetSceneDevice(RTCScene scene);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function returns the device object the scene got created in. The returned handle own one additional reference to the device object, thus you should need to call rtcReleaseDevice when the returned handle is no longer required.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcReleaseDevice]</p>
