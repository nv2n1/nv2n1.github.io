---
title: "rtcDetachGeometry(3)"
name: "rtcdetachgeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcdetachgeometry/"
description: "rtcDetachGeometry – This function detaches a geometry identified by its geometry ID (geomID argument) from a scene (scene argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcDetachGeometry - detaches a geometry from the scene
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcDetachGeometry(RTCScene scene, unsigned int geomID);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function detaches a geometry identified by its geometry ID (geomID argument) from a scene (scene argument). When detached, the geometry is no longer contained in the scene.</p>
<p>This function is thread-safe, thus multiple threads can detach geometries from a scene at the same time.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcAttachGeometry], [rtcAttachGeometryByID]</p>
