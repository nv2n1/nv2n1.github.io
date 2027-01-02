---
title: "rtcSetGeometryMaxRadiusScale(3)"
name: "rtcsetgeometrymaxradiusscale"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetgeometrymaxradiusscale/"
description: "rtcSetGeometryMaxRadiusScale – The rtcSetMaxGeometryScale function specifies a maximal scaling factor for curve radii used by the min-width feature."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetGeometryMaxRadiusScale - assigns a maximal curve radius scale factor for min-width feature
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetGeometryMaxRadiusScale(RTCGeometry geometry, float maxRadiusScale);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcSetMaxGeometryScale function specifies a maximal scaling factor for curve radii used by the min-width feature.</p>
<p>The min-width feature can increase the radius of curves and points, in order to reduce aliasing and improve render times. The feature is disabled by default and has to get enabled using the EMBREE_MIN_WIDTH cmake option.</p>
<p>To use the feature, one has to specify a maximal curve radius scaling factor using the [rtcSetGeometryMaxRadiusScale] function. This factor should be a small number (e.g. 4) as the constructed BVH bounds get increased in order to bound the curve in the worst case of maximal radii.</p>
<p>One also has to set the minWidthDistanceFactor in the RTCRayQueryContext when tracing a ray. This factor controls the target radius size of a curve or point at some distance away of the ray origin.</p>
<p>For each control point p with radius r of a curve or point primitive, the primitive intersectors first calculate a target radius r’ as:</p>
<dl> 
 
<dd> <pre>r' = length(p-ray_org) * minWidthDistanceFactor
    </pre> </dd>
</dl>
<p>Typically the minWidthDistanceFactor is set by the application such that the target radius projects to the width of half a pixel (thus primitive diameter is pixel sized).</p>
<p>The target radius r’ is then clamped against the minimal bound r and maximal bound maxRadiusScale*r to obtain the final radius r’’:</p>
<dl> 
 
<dd> <pre>r'' = max(r, min(r', maxRadiusScale*r))
    </pre> </dd>
</dl>
<p>Thus curves or points close to the camera are rendered with a normal radii r, and curves or points far from the camera are not enlarged too much, as this would be very expensive to render.</p>
<p>When rtcSetGeometryMaxRadiusScale function is not invoked for a curve or point geometry (or if the maximal scaling factor is set to 1.0), then the curve or point geometry renders normally, with radii not modified by the min-width feature.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcInitRayQueryContext]</p>
