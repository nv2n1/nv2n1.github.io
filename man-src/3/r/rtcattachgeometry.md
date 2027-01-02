---
title: "rtcAttachGeometry(3)"
name: "rtcattachgeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcattachgeometry/"
description: "rtcAttachGeometry – The rtcAttachGeometry function attaches a geometry (geometry argument) to a scene (scene argument) and assigns a geometry ID to that geometry."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcAttachGeometry - attaches a geometry to the scene
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
unsigned int rtcAttachGeometry(
  RTCScene scene,
  RTCGeometry geometry
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcAttachGeometry function attaches a geometry (geometry argument) to a scene (scene argument) and assigns a geometry ID to that geometry. All geometries attached to a scene are defined to be included inside the scene. A geometry can get attached to multiple scenes. The geometry ID is unique for the scene, and is used to identify the geometry when hit by a ray during ray queries.</p>
<p>This function is thread-safe, thus multiple threads can attach geometries to a scene in parallel.</p>
<p>The geometry IDs are assigned sequentially, starting from 0, as long as no geometry got detached. If geometries got detached, the implementation will reuse IDs in an implementation dependent way. Consequently sequential assignment is no longer guaranteed, but a compact range of IDs.</p>
<p>These rules allow the application to manage a dynamic array to efficiently map from geometry IDs to its own geometry representation. Alternatively, the application can also use per-geometry user data to map to its geometry representation. See rtcSetGeometryUserData and rtcGetGeometryUserData for more information.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSetGeometryUserData], [rtcGetGeometryUserData]</p>
