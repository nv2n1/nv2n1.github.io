---
title: "RTCFeatureFlags(3)"
name: "rtcfeatureflags"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcfeatureflags/"
description: "RTCFeatureFlags – The RTCFeatureFlags enum specify a bit mask to enable specific ray tracing features for ray query operations."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>RTCFeatureFlags - specifies features to enable
  for ray queries
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore_ray.h&gt;
enum RTCFeatureFlags
{
  RTC_FEATURE_FLAG_NONE = 0,
  
  RTC_FEATURE_FLAG_MOTION_BLUR = 1 &lt;&lt; 0,
  RTC_FEATURE_FLAG_TRIANGLE = 1 &lt;&lt; 1,
  RTC_FEATURE_FLAG_QUAD = 1 &lt;&lt; 2,
  RTC_FEATURE_FLAG_GRID = 1 &lt;&lt; 3,
  RTC_FEATURE_FLAG_SUBDIVISION = 1 &lt;&lt; 4,
  RTC_FEATURE_FLAG_POINT = ... ,
  RTC_FEATURE_FLAG_CURVES = ... ,
 
  RTC_FEATURE_FLAG_CONE_LINEAR_CURVE = 1 &lt;&lt; 5,
  RTC_FEATURE_FLAG_ROUND_LINEAR_CURVE  = 1 &lt;&lt; 6,
  RTC_FEATURE_FLAG_FLAT_LINEAR_CURVE = 1 &lt;&lt; 7,
  RTC_FEATURE_FLAG_ROUND_BEZIER_CURVE = 1 &lt;&lt; 8,
  RTC_FEATURE_FLAG_FLAT_BEZIER_CURVE = 1 &lt;&lt; 9,
  RTC_FEATURE_FLAG_NORMAL_ORIENTED_BEZIER_CURVE = 1 &lt;&lt; 10,
  RTC_FEATURE_FLAG_ROUND_BSPLINE_CURVE = 1 &lt;&lt; 11,
  RTC_FEATURE_FLAG_FLAT_BSPLINE_CURVE = 1 &lt;&lt; 12,
  RTC_FEATURE_FLAG_NORMAL_ORIENTED_BSPLINE_CURVE = 1 &lt;&lt; 13,
  RTC_FEATURE_FLAG_ROUND_HERMITE_CURVE = 1 &lt;&lt; 14,
  RTC_FEATURE_FLAG_FLAT_HERMITE_CURVE = 1 &lt;&lt; 15,
  RTC_FEATURE_FLAG_NORMAL_ORIENTED_HERMITE_CURVE = 1 &lt;&lt; 16,
  RTC_FEATURE_FLAG_ROUND_CATMULL_ROM_CURVE = 1 &lt;&lt; 17,
  RTC_FEATURE_FLAG_FLAT_CATMULL_ROM_CURVE = 1 &lt;&lt; 18,
  RTC_FEATURE_FLAG_NORMAL_ORIENTED_CATMULL_ROM_CURVE = 1 &lt;&lt; 19,
  RTC_FEATURE_FLAG_SPHERE_POINT = 1 &lt;&lt; 20,
  RTC_FEATURE_FLAG_DISC_POINT = 1 &lt;&lt; 21,
  RTC_FEATURE_FLAG_ORIENTED_DISC_POINT = 1 &lt;&lt; 22,
  RTC_FEATURE_FLAG_ROUND_CURVES = ... ,
  RTC_FEATURE_FLAG_FLAT_CURVES = ... ,
  RTC_FEATURE_FLAG_NORMAL_ORIENTED_CURVES = ... ,
  
  RTC_FEATURE_FLAG_LINEAR_CURVES = ... ,
  RTC_FEATURE_FLAG_BEZIER_CURVES = ... ,
  RTC_FEATURE_FLAG_BSPLINE_CURVES = ... ,
  RTC_FEATURE_FLAG_HERMITE_CURVES = ... ,
  
  RTC_FEATURE_FLAG_INSTANCE = 1 &lt;&lt; 23,
  RTC_FEATURE_FLAG_FILTER_FUNCTION_IN_ARGUMENTS = 1 &lt;&lt; 24,
  RTC_FEATURE_FLAG_FILTER_FUNCTION_IN_GEOMETRY = 1 &lt;&lt; 25,
  RTC_FEATURE_FLAG_FILTER_FUNCTION = ... ,
  RTC_FEATURE_FLAG_USER_GEOMETRY_CALLBACK_IN_ARGUMENTS = 1 &lt;&lt; 26,
  RTC_FEATURE_FLAG_USER_GEOMETRY_CALLBACK_IN_GEOMETRY = 1 &lt;&lt; 27,
  RTC_FEATURE_FLAG_USER_GEOMETRY = ... ,
  RTC_FEATURE_FLAG_32_BIT_RAY_MASK = 1 &lt;&lt; 28,
  RTC_FEATURE_FLAG_ALL = 0xffffffff
};
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The RTCFeatureFlags enum specify a bit mask to enable specific ray tracing features for ray query operations. The feature flags are passed to the rtcIntersect1/4/8/16 and rtcOccluded1/4/8/16 functions through the RTCIntersectArguments and RTCOccludedArguments structures. Only a ray tracing feature whose bit is enabled in the feature mask can get used. If a feature bit is not set, the behaviour is undefined, thus the feature may work or not. To enable multiple features the respective features have to get combined using a bitwise OR operation.</p>
<p>The purpose of feature flags is to reduce code size on the GPU by enabling just the features required to render the scene. On the CPU there is no need to use feature flags, and the default of all features enabled (RTC_FEATURE_FLAG_ALL) can just be kept.</p>
<p>The following features can get enabled using feature flags:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_MOTION_BLUR: Enables motion blur for all geometry types.</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_TRIANGLE: Enables triangle geometries (RTC_GEOMETRY_TYPE_TRIANGLE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_QUAD: Enables quad geometries (RTC_GEOMETRY_TYPE_QUAD).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_GRID: Enables grid geometries (RTC_GEOMETRY_TYPE_GRID).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_SUBDIVISION: Enables subdivision geometries (RTC_GEOMETRY_TYPE_SUBDIVISION).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_POINT: Enables all point geometry types (RTC_GEOMETRY_TYPE_XXX_POINT)</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_CURVES: Enables all curve geometry types (RTC_GEOMETRY_TYPE_XXX_YYY_CURVE)</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_ROUND_CURVES: Enables all round curves (RTC_GEOMETRY_TYPE_ROUND_XXX_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_FLAT_CURVES: Enables all flat curves (RTC_GEOMETRY_TYPE_FLAT_XXX_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_NORMAL_ORIENTED_CURVES: Enables all normal oriented curves (RTC_GEOMETRY_TYPE_NORMAL_ORIENTED_XXX_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_LINEAR_CURVES: Enables all linear curves (RTC_GEOMETRY_TYPE_XXX_LINEAR_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_BEZIER_CURVES: Enables all Bézier curves (RTC_GEOMETRY_TYPE_XXX_BEZIER_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_BSPLINE_CURVES: Enables all B-spline curves (RTC_GEOMETRY_TYPE_XXX_BSPLINE_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_HERMITE_CURVES: Enables all Hermite curves (RTC_GEOMETRY_TYPE_XXX_HERMITE_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_CONE_LINEAR_CURVE: Enables cone geometry type (RTC_GEOMETRY_TYPE_CONE_LINEAR_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_ROUND_LINEAR_CURVE: Enables round linear curves (RTC_GEOMETRY_TYPE_ROUND_LINEAR_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_FLAT_LINEAR_CURVE: Enables flat linear curves (RTC_GEOMETRY_TYPE_FLAT_LINEAR_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_ROUND_BEZIER_CURVE: Enables round Bézier curves (RTC_GEOMETRY_TYPE_ROUND_BEZIER_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_FLAT_BEZIER_CURVE: Enables flat Bézier curves (RTC_GEOMETRY_TYPE_FLAT_BEZIER_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_NORMAL_ORIENTED_BEZIER_CURVE: Enables normal oriented Bézier curves (RTC_GEOMETRY_TYPE_NORMAL_ORIENTED_BEZIER_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_ROUND_BSPLINE_CURVE: Enables round B-spline curves (RTC_GEOMETRY_TYPE_ROUND_BSPLINE_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_FLAT_BSPLINE_CURVE: Enables flat B-spline curves (RTC_GEOMETRY_TYPE_FLAT_BSPLINE_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_NORMAL_ORIENTED_BSPLINE_CURVE: Enables normal oriented B-spline curves (RTC_GEOMETRY_TYPE_NORMAL_ORIENTED_BSPLINE_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_ROUND_HERMITE_CURVE: Enables round Hermite curves (RTC_GEOMETRY_TYPE_ROUND_HERMITE_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_FLAT_HERMITE_CURVE: Enables flat Hermite curves (RTC_GEOMETRY_TYPE_FLAT_HERMITE_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_NORMAL_ORIENTED_HERMITE_CURVE: Enables normal oriented Hermite curves (RTC_GEOMETRY_TYPE_NORMAL_ORIENTED_HERMITE_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_ROUND_CATMULL_ROM_CURVE: Enables round Catmull Rom curves (RTC_GEOMETRY_TYPE_ROUND_CATMULL_ROM_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_FLAT_CATMULL_ROM_CURVE: Enables flat Catmull Rom curves (RTC_GEOMETRY_TYPE_FLAT_CATMULL_ROM_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_NORMAL_ORIENTED_CATMULL_ROM_CURVE: Enables normal oriented Catmull Rom curves (RTC_GEOMETRY_TYPE_NORMAL_ORIENTED_CATMULL_ROM_CURVE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_SPHERE_POINT: Enables sphere geometry type (RTC_GEOMETRY_TYPE_SPHERE_POINT).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_DISC_POINT: Enables disc geometry type (RTC_GEOMETRY_TYPE_DISC_POINT).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_ORIENTED_DISC_POINT: Enables oriented disc geometry types (RTC_GEOMETRY_TYPE_ORIENTED_DISC_POINT).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_INSTANCE: Enables instance geometries (RTC_GEOMETRY_TYPE_INSTANCE).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_FILTER_FUNCTION_IN_ARGUMENTS: Enables filter functions passed through intersect arguments.</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_FILTER_FUNCTION_IN_GEOMETRY: Enable filter functions passed through geometry.</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_FILTER_FUNCTION: Enables filter functions (argument and geometry version).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_USER_GEOMETRY_CALLBACK_IN_ARGUMENTS: Enables RTC_GEOMETRY_TYPE_USER with function pointer passed through intersect arguments.</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_USER_GEOMETRY_CALLBACK_IN_GEOMETRY: Enables RTC_GEOMETRY_TYPE_USER with function pointer passed through geometry object.</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_USER_GEOMETRY: Enables RTC_GEOMETRY_TYPE_USER geometries (both argument and geometry callback versions).</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_32_BIT_RAY_MASK: Enables full 32 bit ray masks. If not used, only the lower 7 bits in the ray mask are handled correctly.</dd> 
<dt>•</dt> 
<dd>RTC_FEATURE_FLAG_ALL: Enables all features (default).</dd>
</dl> <h3>EXIT STATUS</h3> <h3>SEE ALSO</h3>
<p>[rtcIntersect1], [rtcIntersect4/8/16], [rtcOccluded1], [rtcOccluded4/8/16],</p>
