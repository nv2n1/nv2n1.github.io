---
title: "rtcInitQuaternionDecomposition(3)"
name: "rtcinitquaterniondecomposition"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcinitquaterniondecomposition/"
description: "rtcInitQuaternionDecomposition – The rtcInitQuaternionDecomposition function initializes a RTCQuaternionDecomposition structure to represent an identity transformation."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcInitQuaternionDecomposition - initializes quaternion decomposition
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>void rtcInitQuaternionDecomposition(
  struct RTCQuaternionDecomposition* qd
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcInitQuaternionDecomposition function initializes a RTCQuaternionDecomposition structure to represent an identity transformation.</p> <h3>EXIT STATUS</h3>
<p>No error code is set by this function.</p> <h3>SEE ALSO</h3>
<p>[rtcSetGeometryTransformQuaternion], [RTCQuaternionDecomposition]</p>
