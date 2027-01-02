---
title: "rtcCommitGeometry(3)"
name: "rtccommitgeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtccommitgeometry/"
description: "rtcCommitGeometry – The rtcCommitGeometry function is used to commit all geometry changes performed to a geometry (geometry parameter)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcCommitGeometry - commits geometry changes
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcCommitGeometry(RTCGeometry geometry);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcCommitGeometry function is used to commit all geometry changes performed to a geometry (geometry parameter). After a geometry gets modified, this function must be called to properly update the internal state of the geometry to perform interpolations using rtcInterpolate or to commit a scene containing the geometry using rtcCommitScene.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcInterpolate], [rtcCommitScene]</p>
