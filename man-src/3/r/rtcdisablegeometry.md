---
title: "rtcDisableGeometry(3)"
name: "rtcdisablegeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcdisablegeometry/"
description: "rtcDisableGeometry – The rtcDisableGeometry function disables the specified geometry (geometry argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcDisableGeometry - disables the geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcDisableGeometry(RTCGeometry geometry);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcDisableGeometry function disables the specified geometry (geometry argument). A disabled geometry is not rendered. Each geometry is enabled by default at construction time.</p>
<p>After disabling a geometry, the scene containing that geometry must be committed using rtcCommitScene for the change to have effect.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewGeometry], [rtcEnableGeometry], [rtcCommitScene]</p>
