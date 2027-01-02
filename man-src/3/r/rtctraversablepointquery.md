---
title: "rtcTraversablePointQuery(3)"
name: "rtctraversablepointquery"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtctraversablepointquery/"
description: "rtcTraversablePointQuery – The rtcTraversablePointQuery function is equivalent to rtcPointQuery but takes a traversable object (traversable argument) instead of a scene object."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcTraversablePointQuery - traverses the BVH with a point query object
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcTraversablePointQuery(
  RTCTraversable traversable,
  struct RTCPointQuery* query,
  struct RTCPointQueryContext* context,
  struct RTCPointQueryFunction* queryFunc,
  void* userPtr
);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcTraversablePointQuery function is equivalent to rtcPointQuery but takes a traversable object (traversable argument) instead of a scene object.</p>
<p>For more details, refer to the documentation of rtcPointQuery.</p> <h3>EXIT STATUS</h3>
<p>For performance reasons this function does not do any error checks, thus will not set any error flags on failure.</p> <h3>SEE ALSO</h3>
<p>[rtcPointQuery], [rtcGetSceneTraversable]</p>
