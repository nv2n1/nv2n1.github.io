---
title: "Math::Polygon(3)"
name: "math-polygon"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-polygon/"
description: "Math::Polygon – Class for maintaining polygon data"
---

<p>Math::Polygon – Class for maintaining polygon data</p> <h2>SYNOPSIS</h2>
<pre><code>  my $poly = Math::Polygon-&gt;new( [1,2], [2,4], [5,7], [1,2] );
  print $poly-&gt;nrPoints;
  my @p    = $poly-&gt;points;
  my ($xmin, $ymin, $xmax, $ymax) = $poly-&gt;bbox;
  my $area   = $poly-&gt;area;
  my $l      = $poly-&gt;perimeter;
  if($poly-&gt;isClockwise) { ... };
  my $rot    = $poly-&gt;startMinXY;
  my $center = $poly-&gt;centroid;
  if($poly-&gt;contains($point)) { ... };
  my $boxed  = $poly-&gt;lineClip($xmin, $xmax, $ymin, $ymax);
  # [2.00] Stack-trace for errors, add this to your script
  # to see where your math goes wrong:
  use Log::Report mode =&gt; "DEBUG";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an Object Oriented interface around Math::Polygon::Calc, Math::Polygon::Clip, and other. Together, these modules provide basic transformations on 2D polygons in pure perl.</p>
<p><b>WARNING:</b> These computations may show platform dependent rounding differences. These may also originate from compilation options of the Perl version you installed.</p>
<p><b>TIP:</b> When you need better accuracy, you may use Math::BigFloat to represent coordinate values. Of course, this has a considerable price in performance.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$any-&gt;<b>new</b>(%options, [@points], %options)</dt> 
<dd>You may add %options before and/or after the @points. You may also use the &quot;points&quot; option to set the points. Each point in @points is (a references) to an ARRAY with two elements: an X and a Y coordinate. <p>When new() is called as instance method, it is believed that the new polygon is derived from the callee, and therefore some facts (like clockwise or anti-clockwise direction) will get copied unless overruled.</p>  <pre> -Option   --Default
  bbox       undef
  clockwise  undef
  points     undef
    </pre> </dd>
</dl> <dl> 
<dt>bbox =&gt; [$xmin,$ymin, $xmax,$ymax]</dt> 
<dd>Usually computed from the shape automatically, but can also be overruled (for instance because it is already known). See <b>bbox()</b>.</dd> 
<dt>clockwise =&gt; BOOLEAN</dt> 
<dd>Is not specified, it will be computed by the <b>isClockwise()</b> method on demand.</dd> 
<dt>points =&gt; \@points</dt> 
<dd>See <b>points()</b> and <b>nrPoints()</b>.</dd>
</dl> <p>example: creation of new polygon</p>

<pre>  my $p = Math::Polygon-&gt;new([1,0],[1,1],[0,1],[0,0],[1,0]);
  my @p = ([1,0],[1,1],[0,1],[0,0],[1,0]);
  my $p = Math::Polygon-&gt;new(points =&gt; \@p);
</pre> <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>nrPoints</b>()</dt> 
<dd>Returns the number of points,</dd> 
<dt>$obj-&gt;<b>order</b>()</dt> 
<dd>Returns the number of (unique?) points: one less than <b>nrPoints()</b> because we (usually) have a closed polygon.</dd> 
<dt>$obj-&gt;<b>point</b>( $index, [$index,...] )</dt> 
<dd>Returns the point with the specified $index or INDEXES. In SCALAR context, only the first $index is used. <p>example:</p>  <pre>  my $point = $poly-&gt;point(2);
  my ($first, $last) = $poly-&gt;point(0, -1);
    </pre> </dd> 
<dt>$obj-&gt;<b>points</b>( [FORMAT] )</dt> 
<dd>In LIST context, the points are returned as list, otherwise as reference to an ARRAY of points. <p>[1.09] When a &quot;FORMAT&quot; is given, each coordinate will get processed. This may be useful to hide platform specific rounding errors. &quot;FORMAT&quot; may be a CODE reference or a printf() alike string. See <b>Math::Polygon::Calc::polygon_format()</b>.</p> <p>example:</p>  <pre>  my @points = $poly-&gt;points;
  my $first  = $points[0];
  my $x0 = $points[0][0];    # == $first-&gt;[0]  --&gt; X
  my $y0 = $points[0][1];    # == $first-&gt;[1]  --&gt; Y
  my @points = $poly-&gt;points(&quot;%.2f&quot;);
    </pre> </dd>
</dl> <h3>Geometry</h3>
<dl> 
<dt>$obj-&gt;<b>area</b>()</dt> 
<dd>Returns the area enclosed by the polygon. The last point of the list must be the same as the first to produce a correct result. The computed result is cached. Function <b>Math::Polygon::Calc::polygon_area()</b>. <p>example:</p>  <pre>  my $area = $poly-&gt;area;
  print &quot;$area $poly_units ^2\n&quot;;
    </pre> </dd> 
<dt>$obj-&gt;<b>bbox</b>()</dt> 
<dd>Returns a list with four elements: (xmin, ymin, xmax, ymax), which describe the bounding box of the polygon (all points of the polygon are inside that area). The computation is expensive, and therefore, the results are cached. Function <b>Math::Polygon::Calc::polygon_bbox()</b>. <p>example:</p>  <pre>  my ($xmin, $ymin, $xmax, $ymax) = $poly-&gt;bbox;
    </pre> </dd> 
<dt>$obj-&gt;<b>beautify</b>(%options)</dt> 
<dd>Returns a new, beautified version of this polygon. Function <b>Math::Polygon::Calc::polygon_beautify()</b>. <p>Polygons, certainly after some computations, can have a lot of horrible artifacts: points which are double, spikes, etc.</p>  <pre> -Option       --Default
  remove_spikes  false
    </pre> </dd>
</dl> <dl> 
<dt>remove_spikes =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>centroid</b>(%options)</dt> 
<dd>Returns the centroid location of the polygon. The last point of the list must be the same as the first to produce a correct result. The computed result is cached. Function <b>Math::Polygon::Calc::polygon_centroid()</b>. <p><b>Be aware</b> that this algorithm does not like very flat polygons.</p>  <pre> -Option  --Default
  is_large  false
    </pre> </dd>
</dl> <dl> 
<dt>is_large =&gt; BOOLEAN</dt> 
<dd>[2.00] When the polygon is large with respect to its distance to the origin, we do not need to be afraid for rounding errors. When set, the calculation will be a bit faster.</dd>
</dl> <p>example:</p>

<pre>  my $center = $poly-&gt;centroid;
  my ($cx, $cy) = @$center;
</pre> <dl> 
<dt>$obj-&gt;<b>clockwise</b>()</dt> 
<dd>Make sure the points are in clockwise order. <p>example:</p>  <pre>  $poly-&gt;clockwise;
    </pre> </dd> 
<dt>$obj-&gt;<b>contains</b>($point)</dt> 
<dd>Returns a truth value indicating whether the point is inside the polygon or not. On the edge is inside.</dd> 
<dt>$obj-&gt;<b>counterClockwise</b>()</dt> 
<dd>Make sure the points are in counter-clockwise order. <p>example:</p>  <pre>  $poly-&gt;counterClockwise
    </pre> </dd> 
<dt>$obj-&gt;<b>distance</b>($point)</dt> 
<dd>[1.05] Returns the distance of the point to the closest point on the border of the polygon, zero if the point is on an edge.</dd> 
<dt>$obj-&gt;<b>equal</b>(($other|\@points, [$tolerance]) | @points)</dt> 
<dd>Compare two polygons on the level of @points. When the polygons are the same but rotated or mirrored, this returns &quot;false&quot;. See <b>same()</b> for the more thorrow (and expensive) comparison. Function <b>Math::Polygon::Calc::polygon_equal()</b>. <p>example:</p>  <pre>  if($poly-&gt;equal($other_poly, 0.1)) ...
  if($poly-&gt;equal(\@points, 0.1)) ...
  if($poly-&gt;equal(@points)) ...
    </pre> </dd> 
<dt>$obj-&gt;<b>isClockwise</b>()</dt> 
<dd>The points are (in majority) orded in the direction of the hands of the clock. This calculation is quite expensive (same effort as calculating the area of the polygon), and the result is therefore cached. <p>example:</p>  <pre>  if($poly-&gt;isClockwise) ...
    </pre> </dd> 
<dt>$obj-&gt;<b>isClosed</b>()</dt> 
<dd>Returns &quot;true&quot; if the first point of the poly definition is the same as the last point.</dd> 
<dt>$obj-&gt;<b>perimeter</b>()</dt> 
<dd>The length of the line of the polygon. This can also be used to compute the length of any line: of the last point is not equal to the first, then a line is presumed; for a polygon they must match. Function <b>Math::Polygon::Calc::polygon_perimeter()</b>. <p>example:</p>  <pre>  my $fence = $poly-&gt;perimeter;
  print &quot;fence length: $fence $poly_units\n&quot;
    </pre> </dd> 
<dt>$obj-&gt;<b>same</b>(($other|\@points, [$tolerance]) | @points)</dt> 
<dd>[1.12] Compare two polygons, where the polygons may be rotated or mirrored wrt each other. This is (much) slower than <b>equal()</b>, but some algorithms will cause un unpredictable rotation in the result. Function <b>Math::Polygon::Calc::polygon_same()</b>. <p>example:</p>  <pre>  if($poly-&gt;same($other_poly, 0.1)) ...
  if($poly-&gt;same(\@points, 0.1)) ...
  if($poly-&gt;same(@points)) ...
    </pre> </dd> 
<dt>$obj-&gt;<b>startMinXY</b>()</dt> 
<dd>Returns a new polygon object, where the points are rotated in such a way that the point which is closest to the left-bottom point of the bounding box has become the first. <p>Function <b>Math::Polygon::Calc::polygon_start_minxy()</b>.</p> </dd>
</dl> <h3>Transformations</h3>
<p>Implemented in Math::Polygon::Transform: changes on the structure of the polygon except clipping. All functions return a new polygon object or &quot;undef&quot;.</p>
<dl> 
<dt>$obj-&gt;<b>grid</b>(%options)</dt> 
<dd>Returns a polygon object with the points snapped to grid points. See <b>Math::Polygon::Transform::polygon_grid()</b>.  <pre> -Option--Default
  raster  1.0
    </pre> </dd>
</dl> <dl> 
<dt>raster =&gt; FLOAT</dt> 
<dd>The raster size, which determines the points to round to. The origin &quot;[0,0]&quot; is always on a grid-point. When the raster value is zero, no transformation will take place.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>mirror</b>(%options)</dt> 
<dd>Mirror the polygon in a line. Only one of the options can be provided. Some programs call this &quot;flip&quot; or &quot;flop&quot;.  <pre> -Option--Default
  b       0
  line    &lt;C&lt;undef&gt;&gt;
  rc      undef
  x       undef
  y       undef
    </pre> </dd>
</dl> <dl> 
<dt>b =&gt; FLOAT</dt> 
<dd>Only used in combination with option &quot;rc&quot; to describe a line.</dd> 
<dt>line =&gt; [POINT, POINT]</dt> 
<dd>Alternative way to specify the mirror line. The &quot;rc&quot; and &quot;b&quot; are computed from the two points of the line.</dd> 
<dt>rc =&gt; FLOAT</dt> 
<dd>Description of the line which is used to mirror in. The line is &quot;y= rc*x+b&quot;. The &quot;rc&quot; equals &quot;-dy/dx&quot;, the firing angle. If &quot;undef&quot; is explicitly specified then &quot;b&quot; is used as constant x: it's a vertical mirror.</dd> 
<dt>x =&gt; FLOAT</dt> 
<dd>Mirror in the line &quot;x=value&quot;, which means that &quot;y&quot; stays unchanged.</dd> 
<dt>y =&gt; FLOAT</dt> 
<dd>Mirror in the line &quot;y=value&quot;, which means that &quot;x&quot; stays unchanged.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>move</b>(%options)</dt> 
<dd>Returns a moved polygon object: all point are moved over the indicated distance. See <b>Math::Polygon::Transform::polygon_move()</b>.  <pre> -Option--Default
  dx      0
  dy      0
    </pre> </dd>
</dl> <dl> 
<dt>dx =&gt; FLOAT</dt> 
<dd>Displacement in the horizontal direction.</dd> 
<dt>dy =&gt; FLOAT</dt> 
<dd>Displacement in the vertical direction.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>resize</b>(%options)</dt> 
<dd>Returns a resized polygon object. See <b>Math::Polygon::Transform::polygon_resize()</b>.  <pre> -Option--Default
  center  [0,0]
  scale   1.0
  xscale  &lt;scale&gt;
  yscale  &lt;scale&gt;
    </pre> </dd>
</dl> <dl> 
<dt>center =&gt; $point</dt> 
 
<dt>scale =&gt; FLOAT</dt> 
<dd>Resize the polygon with the indicated factor. When the factor is larger than 1, the resulting polygon with grow, when small it will be reduced in size. The scale will be respective from the center.</dd> 
<dt>xscale =&gt; FLOAT</dt> 
<dd>Specific scaling factor in the horizontal direction.</dd> 
<dt>yscale =&gt; FLOAT</dt> 
<dd>Specific scaling factor in the vertical direction.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>rotate</b>(%options)</dt> 
<dd>Returns a rotated polygon object: all point are moved over the indicated distance. See <b>Math::Polygon::Transform::polygon_rotate()</b>.  <pre> -Option --Default
  center   [0,0]
  degrees  0
  radians  0
    </pre> </dd>
</dl> <dl> 
<dt>center =&gt; POINT</dt> 
 
<dt>degrees =&gt; FLOAT</dt> 
<dd>specify rotation angle in degrees (between -180 and 360).</dd> 
<dt>radians =&gt; FLOAT</dt> 
<dd>specify rotation angle in rads (between -pi and 2*pi)</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>simplify</b>(%options)</dt> 
<dd>Returns a polygon object where points are removed. See <b>Math::Polygon::Transform::polygon_simplify()</b>.  <pre> -Option    --Default
  max_points  undef
  same        0.0001
  slope       undef
    </pre> </dd>
</dl> <dl> 
<dt>max_points =&gt; INTEGER</dt> 
<dd>First, &quot;same&quot; and &quot;slope&quot; reduce the number of points. Then, if there are still more than the specified number of points left, the points with the widest angles will be removed until the specified maximum number is reached.</dd> 
<dt>same =&gt; FLOAT</dt> 
<dd>The distance between two points to be considered &quot;the same&quot; point. The value is used as radius of the circle.</dd> 
<dt>slope =&gt; FLOAT</dt> 
<dd>With three points X(n),X(n+1),X(n+2), the point X(n+1) will be removed if the length of the path over all three points is less than &quot;slope&quot; longer than the direct path between X(n) and X(n+2). <p>The slope will not be removed around the starting point of the polygon. Removing points will change the area of the polygon.</p> </dd>
</dl>  <h3>Clipping</h3>
<dl> 
<dt>$obj-&gt;<b>fillClip1</b>($box)</dt> 
<dd>Clipping a polygon into rectangles can be done in various ways. With this algorithm, the parts of the polygon which are outside the $box are mapped on the borders. The polygon stays in one piece, but may have vertices which are followed in two directions. <p>Returned is one polygon, which is cleaned from double points, spikes and superfluous intermediate points, or &quot;undef&quot; when no polygon is outside the $box. Function <b>Math::Polygon::Clip::polygon_fill_clip1()</b>.</p> </dd> 
<dt>$obj-&gt;<b>lineClip</b>($box)</dt> 
<dd>Returned is a LIST of ARRAYS-of-points containing line pieces from the input polygon. Function <b>Math::Polygon::Clip::polygon_line_clip()</b>.</dd>
</dl> <h3>Display</h3>
<dl> 
<dt>$obj-&gt;<b>string</b>( [FORMAT] )</dt> 
<dd>Print the polygon. <p>[1.09] When a &quot;FORMAT&quot; is specified, all coordinates will get formatted first. This may hide platform dependent rounding differences.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Math-Polygon version 2.00, built on September 04, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2004-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
