---
title: "rtcSetGeometrySubdivisionMode(3)"
name: "rtcsetgeometrysubdivisionmode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometrysubdivisionmode/"
description: "rtcSetGeometrySubdivisionMode – The rtcSetGeometrySubdivisionMode function sets the subdivision mode (mode parameter) for the topology (topologyID parameter) of the specified subdivision geometry (geometry..."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometrySubdivisionMode - sets the subdivision mode
  of a subdivision geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometrySubdivisionMode(
  RTCGeometry geometry,
  unsigned int topologyID,
  enum RTCSubdivisionMode mode
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetGeometrySubdivisionMode function sets the subdivision mode (mode parameter) for the topology (topologyID parameter) of the specified subdivision geometry (geometry parameter).</p>
<p>The subdivision modes can be used to force linear interpolation for certain parts of the subdivision mesh:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_SUBDIVISION_MODE_NO_BOUNDARY: Boundary patches are ignored. This way each rendered patch has a full set of control vertices.</dd> 
<dt>•</dt> 
<dd>RTC_SUBDIVISION_MODE_SMOOTH_BOUNDARY: The sequence of boundary control points are used to generate a smooth B-spline boundary curve (default mode).</dd> 
<dt>•</dt> 
<dd>RTC_SUBDIVISION_MODE_PIN_CORNERS: Corner vertices are pinned to their location during subdivision.</dd> 
<dt>•</dt> 
<dd>RTC_SUBDIVISION_MODE_PIN_BOUNDARY: All vertices at the border are pinned to their location during subdivision. This way the boundary is interpolated linearly. This mode is typically used for texturing to also map texels at the border of the texture to the mesh.</dd> 
<dt>•</dt> 
<dd>RTC_SUBDIVISION_MODE_PIN_ALL: All vertices at the border are pinned to their location during subdivision. This way all patches are linearly interpolated.</dd>
</dl> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[RTC_GEOMETRY_TYPE_SUBDIVISION]</p>
