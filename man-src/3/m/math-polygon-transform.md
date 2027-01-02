---
title: "Math::Polygon::Transform(3)"
name: "math-polygon-transform"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-polygon-transform/"
description: "Math::Polygon::Transform – Polygon transformation"
---

<p>Math::Polygon::Transform – Polygon transformation</p> <h2>INHERITANCE</h2>
<pre> Math::Polygon::Transform
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my @poly = ( [1,2], [2,4], [5,7], [1, 2] );
  my $area = polygon_transform resize =&gt; 3.14, @poly;
  # requires [2.00]
  my $area = polygon_transform +{resize =&gt; 3.14}, @poly;</code></pre><h2>DESCRIPTION</h2>
<p>This package contains polygon transformation algorithms.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>polygon_grid</b>(%options|\%options, @points)</dt> 
<dd>Snap the polygon points to grid points, where artifacts are removed.  <pre> -Option--Default
  raster  1.0
    </pre> </dd>
</dl> <dl> 
<dt>raster =&gt; FLOAT</dt> 
<dd>The raster size, which determines the points to round to. The origin &quot;[0,0]&quot; is always on a grid-point. When the raster value is zero, no transformation will take place.</dd>
</dl> 
<dl> 
<dt><b>polygon_mirror</b>(%options|\%options, @points)</dt> 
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
<dt><b>polygon_move</b>(%options|\%options, @points)</dt> 
<dd>Returns a list of points which are moved over the indicated distance.  <pre> -Option--Default
  dx      0
  dy      0
    </pre> </dd>
</dl> <dl> 
<dt>dx =&gt; FLOAT</dt> 
<dd>Displacement in the horizontal direction.</dd> 
<dt>dy =&gt; FLOAT</dt> 
<dd>Displacement in the vertical direction.</dd>
</dl> <p>example:</p>

<pre>  my @moved = polygon_move dx =&gt; -5.12, @points;
  my @moved = polygon_move +{dx =&gt; -5.12}, @points; # since [2.00]
</pre> <dl> 
<dt><b>polygon_resize</b>(%options|\%options, @points)</dt> 
<dd>Make the polygon smaller or larger, with respect to a center.  <pre> -Option--Default
  center  [0,0]
  scale   1.0
  xscale  &lt;scale&gt;
  yscale  &lt;scale&gt;
    </pre> </dd>
</dl> <dl> 
<dt>center =&gt; POINT</dt> 
 
<dt>scale =&gt; FLOAT</dt> 
<dd>Resize the polygon with the indicated factor. When the factor is larger than 1, the resulting polygon with grow, when small it will be reduced in size. The scale will be respective from the center.</dd> 
<dt>xscale =&gt; FLOAT</dt> 
<dd>Specific scaling factor in the horizontal direction.</dd> 
<dt>yscale =&gt; FLOAT</dt> 
<dd>Specific scaling factor in the vertical direction.</dd>
</dl> 
<dl> 
<dt><b>polygon_rotate</b>(%options|\%options, @points)</dt> 
<dd>Rotate a polygon around a center.  <pre> -Option --Default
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
<dt><b>polygon_simplify</b>(%options|\%options, @points)</dt> 
<dd>   <pre> -Option    --Default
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
</dl>  <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: you need to specify 'x', 'y', 'rc', or 'line'</dt> 
<dd>Cast by <b>polygon_mirror()</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Math-Polygon version 2.00, built on September 04, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2004-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
