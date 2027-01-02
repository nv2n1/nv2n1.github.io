---
title: "rtcGetGeometryThreadSafe(3)"
name: "rtcgetgeometrythreadsafe"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometrythreadsafe/"
description: "rtcGetGeometryThreadSafe – The rtcGetGeometryThreadSafe function returns the geometry that is bound to the specified geometry ID (geomID argument) for the specified scene (scene argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometryThreadSafe - returns the geometry bound to
  the specified geometry ID
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCGeometry rtcGetGeometryThreadSafe(RTCScene scene, unsigned int geomID);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometryThreadSafe function returns the geometry that is bound to the specified geometry ID (geomID argument) for the specified scene (scene argument). This function just looks up the handle and does <i>not</i> increment the reference count. If you want to get ownership of the handle, you need to additionally call rtcRetainGeometry.</p>
<p>This function is thread safe and should NOT get used during rendering. If you need a fast non-thread safe version during rendering please use the [rtcGetGeometry] function.</p> <h3>EXIT STATUS</h3>
<p>On failure NULL is returned and an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcAttachGeometry], [rtcAttachGeometryByID], [rtcGetGeometry]</p>
