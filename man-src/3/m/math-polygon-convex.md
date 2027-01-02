---
title: "Math::Polygon::Convex(3)"
name: "math-polygon-convex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-polygon-convex/"
description: "Math::Polygon::Convex – Collection of convex algorithms"
---

<p>Math::Polygon::Convex – Collection of convex algorithms</p> <h2>INHERITANCE</h2>
<pre> Math::Polygon::Convex
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Polygon::Convex  qw/chainHull_2D/;
  my @points = ( [1,2], [2,4], [5,7], [1,2] );
  my $poly   = chainHull_2D @points;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;convex polygon&quot; around a set of points, is the polygon with a minimal size which contains all points.</p>
<p>This package contains one convex calculation algorithm, but may be extended with alternative implementations in the future.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>chainHull_2D</b>(@points)</dt> 
<dd>Each POINT is an ARRAY of two elements: the X and Y coordinate of a point. Returned is the enclosing convex Math::Polygon object. <p>Algorithm by Dan Sunday, &lt;https://geometryalgorithms.com/Archive/algorithm_0109/algorithm_0109.htm&gt;</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Math-Polygon version 2.00, built on September 04, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2004-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
