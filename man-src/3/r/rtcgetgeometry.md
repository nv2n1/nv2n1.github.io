---
title: "rtcGetGeometry(3)"
name: "rtcgetgeometry"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetgeometry/"
description: "rtcGetGeometry – The rtcGetGeometry function returns the geometry that is bound to the specified geometry ID (geomID argument) for the specified scene (scene argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetGeometry - returns the geometry bound to
  the specified geometry ID
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCGeometry rtcGetGeometry(RTCScene scene, unsigned int geomID);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcGetGeometry function returns the geometry that is bound to the specified geometry ID (geomID argument) for the specified scene (scene argument). This function just looks up the handle and does <i>not</i> increment the reference count. If you want to get ownership of the handle, you need to additionally call rtcRetainGeometry.</p>
<p>This function is not thread safe and thus can be used during rendering. However, it is generally recommended to store the geometry handle inside the application’s geometry representation and look up the geometry handle from that representation directly.</p>
<p>If you need a thread safe version of this function please use [rtcGetGeometryThreadSafe].</p> <h3>EXIT STATUS</h3>
<p>On failure NULL is returned and an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcAttachGeometry], [rtcAttachGeometryByID], [rtcGetGeometryThreadSafe]</p>
