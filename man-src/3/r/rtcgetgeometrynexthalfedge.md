---
title: "rtcGetGeometryNextHalfEdge(3)"
name: "rtcgetgeometrynexthalfedge"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometrynexthalfedge/"
description: "rtcGetGeometryNextHalfEdge – The rtcGetGeometryNextHalfEdge function returns the ID of the next half edge of the specified half edge (edgeID argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryNextHalfEdge - returns the next half edge
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
unsigned int rtcGetGeometryNextHalfEdge(
  RTCGeometry geometry,
  unsigned int edgeID
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryNextHalfEdge function returns the ID of the next half edge of the specified half edge (edgeID argument). For instance in the following example the next half edge of e10 is e11.</p>
<dl> 
 

</dl>
<p>This function can only be used for subdivision geometries. As all topologies of a subdivision geometry share the same face buffer the function does not depend on the topology ID.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetGeometryFirstHalfEdge], [rtcGetGeometryFace], [rtcGetGeometryOppositeHalfEdge], [rtcGetGeometryNextHalfEdge], [rtcGetGeometryPreviousHalfEdge]</p>
