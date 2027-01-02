---
title: "Math::Polygon::Calc(3)"
name: "math-polygon-calc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-polygon-calc/"
description: "Math::Polygon::Calc – Simple polygon calculations"
---

<p>Math::Polygon::Calc – Simple polygon calculations</p> <h2>INHERITANCE</h2>
<pre> Math::Polygon::Calc
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my @poly = ( [1,2], [2,4], [5,7], [1, 2] );
  my ($xmin, $ymin, $xmax, $ymax) = polygon_bbox @poly;
  my $area = polygon_area @poly;
  MY $L    = polygon_perimeter @poly;
  if(polygon_is_clockwise @poly) { ... };
  my @rot  = polygon_start_minxy @poly;</code></pre><h2>DESCRIPTION</h2>
<p>This package contains a wide variaty of relatively easy polygon calculations. More complex calculations are put in separate packages.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>polygon_area</b>(@points)</dt> 
<dd>Returns the area enclosed by the polygon. The last point of the list must be the same as the first to produce a correct result. <p>The algorithm was found at &lt;https://mathworld.wolfram.com/PolygonArea.html&gt;, and sounds:</p>  <pre>  A = abs( 1/2 * (x1y2-x2y1 + x2y3-x3y2 ...)
    </pre> </dd> 
<dt><b>polygon_bbox</b>(@points)</dt> 
<dd>Returns a list with four elements: (xmin, ymin, xmax, ymax), which describe the bounding box of the polygon (all points of the polygon are within that area.</dd> 
<dt><b>polygon_beautify</b>( [\%options], @points )</dt> 
<dd>Polygons, certainly after some computations, can have a lot of horrible artifacts: points which are double, spikes, etc. The optional HASH contains the %options.  <pre> -Option       --Default
  remove_spikes  &lt;C&lt;false&gt;&gt;
    </pre> </dd>
</dl> <dl> 
<dt>remove_spikes =&gt; BOOLEAN</dt> 
<dd>Spikes contain of three successive points, where the first is on the line between the second and the third. The line goes from first to second, but then back to get to the third point. <p>At the moment, only pure horizontal and pure vertical spikes are removed.</p> </dd>
</dl> 
<dl> 
<dt><b>polygon_centroid</b>( [%options|\%options], @points )</dt> 
<dd>Returns the centroid location of the polygon. <p>The last point of the list must be the same as the first (must be 'closed') to produce a correct result.</p> <p><b>warning:</b> When the polygon is very flat, it will not produce a stable result: minor changes in single coordinates will move the centroid too far.</p> <p>The algorithm was found at &lt;https://en.wikipedia.org/wiki/Centroid#Of_a_polygon&gt;</p>  <pre> -Option  --Default
  is_large  false
    </pre> </dd>
</dl> <dl> 
<dt>is_large =&gt; BOOLEAN</dt> 
<dd>When the polygon is small and far from the origin &quot;(0,0)&quot; (as often happens when processing geo coordinates), then rounding errors will have a large impact on result of the algorithm. To avoid this, we will move the poly first close to the origin, and move the calculated center point back. <p>This transform, which cost modest performance, can be disabled with this option. The transformation will also not happen when the first &quot;x&quot; coordinate is an object, like Math::BigFloat.</p> </dd>
</dl> 
<dl> 
<dt><b>polygon_clockwise</b>(@points)</dt> 
<dd>Be sure the polygon points are in clockwise order.</dd> 
<dt><b>polygon_contains_point</b>($point, @points)</dt> 
<dd>Returns &quot;true&quot; if the point is inside the closed polygon. On an edge will be flagged as 'inside'. But be warned of rounding issues, caused by the floating-point calculations used by this algorithm.</dd> 
<dt><b>polygon_counter_clockwise</b>(@points)</dt> 
<dd>Be sure the polygon points are in counter-clockwise order.</dd> 
<dt><b>polygon_distance</b>($point, @polygon)</dt> 
<dd>[1.05] calculate the shortest distance between a point and any vertex of a closed polygon.</dd> 
<dt><b>polygon_equal</b>( \@points1, \@points2, [$tolerance] )</dt> 
<dd>Compare two polygons, on the level of points. When the polygons are the same but rotated, this will return &quot;false&quot;. See <b>polygon_same()</b>.</dd> 
<dt><b>polygon_format</b>($format, @points)</dt> 
<dd>[1.07] Map the $format over all @points, both the X and Y coordinate. This is especially useful to reduce the number of digits in the stringification. For instance, when you want reproducible results in regression scripts. <p>The format is anything supported by printf(), for instance &quot;%5.2f&quot;. Or, you can pass a code reference which accepts a single value.</p> </dd> 
<dt><b>polygon_is_clockwise</b>(@points)</dt> 
 
<dt><b>polygon_is_closed</b>(@points)</dt> 
 
<dt><b>polygon_perimeter</b>(@points)</dt> 
<dd>The length of the line of the polygon. This can also be used to compute the length of any line: of the last point is not equal to the first, then a line is presumed; for a polygon they must match. <p>This is simply Pythagoras.</p>  <pre>  $l = sqrt((x1-x0)^2 + (y1-y0)^2) + sqrt((x2-x1)^2+(y2-y1)^2) + ...
    </pre> </dd> 
<dt><b>polygon_same</b>( \@points1, \@points2, [$tolerance] )</dt> 
<dd>[1.12] Compare two polygons, where the polygons may be rotated or mirrored wrt each other. This is (much) slower than <b>polygon_equal()</b>, but some algorithms will cause un unpredictable rotation in the result.</dd> 
<dt><b>polygon_start_minxy</b>(@points)</dt> 
<dd>Returns the polygon, where the point which is closest to the left-bottom corner of the bounding box is made first.</dd> 
<dt><b>polygon_string</b>(@points)</dt> 

</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: empty polygon is neither closed nor open</dt> 
<dd>Cast by <b>polygon_is_closed()</b></dd> 
<dt>Error: polygon points on a line, so no centroid</dt> 
<dd>Cast by <b>polygon_centroid()</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Math-Polygon version 2.00, built on September 04, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2004-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
