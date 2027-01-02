---
title: "rtcGetGeometryFace(3)"
name: "rtcgetgeometryface"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometryface/"
description: "rtcGetGeometryFace – The rtcGetGeometryFace function returns the ID of the face the specified half edge (edgeID argument) belongs to."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryFace - returns the face of some half edge
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
unsigned int rtcGetGeometryFace(
  RTCGeometry geometry,
  unsigned int edgeID
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryFace function returns the ID of the face the specified half edge (edgeID argument) belongs to. For instance in the following example the face f1 is returned for edges e4, e5, e6, and e7.</p>
<dl> 
 

</dl>
<p>This function can only be used for subdivision geometries. As all topologies of a subdivision geometry share the same face buffer the function does not depend on the topology ID.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcGetGeometryFirstHalfEdge], [rtcGetGeometryFace], [rtcGetGeometryOppositeHalfEdge], [rtcGetGeometryNextHalfEdge], [rtcGetGeometryPreviousHalfEdge]</p>
