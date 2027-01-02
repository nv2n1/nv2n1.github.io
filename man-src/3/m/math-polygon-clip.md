---
title: "Math::Polygon::Clip(3)"
name: "math-polygon-clip"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-polygon-clip/"
description: "Math::Polygon::Clip – frame a polygon in a square"
---

<p>Math::Polygon::Clip – frame a polygon in a square</p> <h2>INHERITANCE</h2>
<pre> Math::Polygon::Clip
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my @poly  = ( [1,2], [2,4], [5,7], [1, 2] );
  my @box   = ( $xmin, $ymin, $xmax, $ymax );
  my $boxed = polygon_clip \@box, @poly;</code></pre><h2>DESCRIPTION</h2>
<p>Cut-off all parts of the polygon which are outside the box</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>polygon_fill_clip1</b>(\@box, @points)</dt> 
<dd>Clipping a polygon into rectangles can be done in various ways. With this algorithm (which I designed myself, but may not be new), the parts of the polygon which are outside the @box are mapped on the borders. The polygon stays in one piece. <p>Returned is one list of points, which is cleaned from double points, spikes and superfluous intermediate points.</p> </dd> 
<dt><b>polygon_fill_clip2</b>(\@box, @points)</dt> 
<dd><b>To be implemented</b>. The polygon falls apart in fragments, which are not connected: paths which are followed in two directions are removed. This is required by some applications, like polygons used in geographical context (country contours and such).</dd> 
<dt><b>polygon_fill_clip3</b>( \@box, $out-$poly, [$in-$polys] )</dt> 
<dd><b>To be implemented</b>. A surrounding polygon, with possible inclussions.</dd> 
<dt><b>polygon_line_clip</b>(\@box, @points)</dt> 
<dd>Returned is a list of ARRAYS (possibly 0 long) containing line pieces from the input polygon (or line). <p>example:</p>  <pre>  my @points = ( [1,2], [2,3], [2,0], [1,-1], [1,2] );
  my @bbox   = ( 0, -2, 2, 2 );
  my @l      = polygon_line_clip \@bbox, @points;
  print scalar @l;      # 1, only one piece found
  my @first = @{$l[0]}; # first is [2,0], [1,-1], [1,2]
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Math-Polygon version 2.00, built on September 04, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2004-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
