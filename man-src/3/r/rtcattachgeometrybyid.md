---
title: "rtcAttachGeometryByID(3)"
name: "rtcattachgeometrybyid"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcattachgeometrybyid/"
description: "rtcAttachGeometryByID – The rtcAttachGeometryByID function attaches a geometry (geometry argument) to a scene (scene argument) and assigns a user provided geometry ID (geomID argument) to that geometry."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcAttachGeometryByID - attaches a geometry to the scene
  using a specified geometry ID
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcAttachGeometryByID(
  RTCScene scene,
  RTCGeometry geometry,
  unsigned int geomID
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcAttachGeometryByID function attaches a geometry (geometry argument) to a scene (scene argument) and assigns a user provided geometry ID (geomID argument) to that geometry. All geometries attached to a scene are defined to be included inside the scene. A geometry can get attached to multiple scenes. The passed user-defined geometry ID is used to identify the geometry when hit by a ray during ray queries. Using this function, it is possible to share the same IDs to refer to geometries inside the application and Embree.</p>
<p>This function is thread-safe, thus multiple threads can attach geometries to a scene in parallel.</p>
<p>The user-provided geometry ID must be unused in the scene, otherwise the creation of the geometry will fail. Further, the user-provided geometry IDs should be compact, as Embree internally creates a vector which size is equal to the largest geometry ID used. Creating very large geometry IDs for small scenes would thus cause a memory consumption and performance overhead.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcAttachGeometry]</p>
