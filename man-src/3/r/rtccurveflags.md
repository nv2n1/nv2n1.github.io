---
title: "RTCCurveFlags(3)"
name: "rtccurveflags"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtccurveflags/"
description: "RTCCurveFlags – The RTCCurveFlags type is used for linear curves to determine if the left and/or right neighbor segment exist."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>RTCCurveFlags - per segment flags for curve geometry
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
enum RTCCurveFlags
{
  RTC_CURVE_FLAG_NEIGHBOR_LEFT  = (1 &lt;&lt; 0), 
  RTC_CURVE_FLAG_NEIGHBOR_RIGHT = (1 &lt;&lt; 1) 
};
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The RTCCurveFlags type is used for linear curves to determine if the left and/or right neighbor segment exist. Therefore one attaches a buffer of type RTC_BUFFER_TYPE_FLAGS to the curve geometry which stores an individual byte per curve segment.</p>
<p>If the RTC_CURVE_FLAG_NEIGHBOR_LEFT flag in that byte is enabled for a curve segment, then the left segment exists (which starts one vertex before the start vertex of the current curve) and the current segment is rendered to properly attach to that segment.</p>
<p>If the RTC_CURVE_FLAG_NEIGHBOR_RIGHT flag in that byte is enabled for a curve segment, then the right segment exists (which ends one vertex after the end vertex of the current curve) and the current segment is rendered to properly attach to that segment.</p>
<p>When not properly specifying left and right flags for linear curves, the rendering at the ending of these curves may not look correct, in particular when round linear curves are viewed from the inside.</p> <h3>EXIT STATUS</h3> <h3>SEE ALSO</h3>
<p>[RTC_GEOMETRY_TYPE_CURVE]</p>
