---
title: "RTC_GEOMETRY_TYPE_USER(3)"
name: "rtc_geometry_type_user"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtc_geometry_type_user/"
description: "RTC_GEOMETRY_TYPE_USER – User-defined geometries contain a number of user-defined primitives, just like triangle meshes contain multiple triangles."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>RTC_GEOMETRY_TYPE_USER - user geometry type
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCGeometry geometry =
  rtcNewGeometry(device, RTC_GEOMETRY_TYPE_USER);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>User-defined geometries contain a number of user-defined primitives, just like triangle meshes contain multiple triangles. The shape of the user-defined primitives is specified through registered callback functions, which enable extending Embree with arbitrary types of primitives.</p>
<p>User-defined geometries are created by passing RTC_GEOMETRY_TYPE_USER to the rtcNewGeometry function call. One has to set the number of primitives (see rtcSetGeometryUserPrimitiveCount), a user data pointer (see rtcSetGeometryUserData), a bounding function closure (see rtcSetGeometryBoundsFunction), as well as user-defined intersect (see rtcSetGeometryIntersectFunction) and occluded (see rtcSetGeometryOccludedFunction) callback functions. The bounding function is used to query the bounds of all time steps of a user primitive, while the intersect and occluded callback functions are called to intersect the primitive with a ray. The user data pointer is passed to each callback invocation and can be used to point to the application’s representation of the user geometry.</p>
<p>The creation of a user geometry typically looks the following:</p>
<dl> 
 
<dd> <pre>RTCGeometry geometry = rtcNewGeometry(device, RTC_GEOMETRY_TYPE_USER);
rtcSetGeometryUserPrimitiveCount(geometry, numPrimitives);
rtcSetGeometryUserData(geometry, userGeometryRepresentation);
rtcSetGeometryBoundsFunction(geometry, boundsFunction);
rtcSetGeometryIntersectFunction(geometry, intersectFunction);
rtcSetGeometryOccludedFunction(geometry, occludedFunction);
    </pre> </dd>
</dl>
<p>Please have a look at the rtcSetGeometryBoundsFunction, rtcSetGeometryIntersectFunction, and rtcSetGeometryOccludedFunction functions on the implementation of the callback functions.</p>
<p>Primitives of a user geometry are ignored during rendering when their bounds are empty, thus bounds have lower&gt;upper in at least one dimension.</p>
<p>See tutorial [User Geometry] for an example of how to use the user-defined geometries.</p> <h3>EXIT STATUS</h3>
<p>On failure NULL is returned and an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewGeometry], [rtcSetGeometryUserPrimitiveCount], [rtcSetGeometryUserData], [rtcSetGeometryBoundsFunction], [rtcSetGeometryIntersectFunction], [rtcSetGeometryOccludedFunction]</p>
