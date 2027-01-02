---
title: "rtcEnableGeometry(3)"
name: "rtcenablegeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcenablegeometry/"
description: "rtcEnableGeometry – The rtcEnableGeometry function enables the specified geometry (geometry argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcEnableGeometry - enables the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcEnableGeometry(RTCGeometry geometry);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcEnableGeometry function enables the specified geometry (geometry argument). Only enabled geometries are rendered. Each geometry is enabled by default at construction time.</p>
<p>After enabling a geometry, the scene containing that geometry must be committed using rtcCommitScene for the change to have effect.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewGeometry], [rtcDisableGeometry], [rtcCommitScene]</p>
