---
title: "Math::Polygon::Surface(3)"
name: "math-polygon-surface"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-polygon-surface/"
description: "Math::Polygon::Surface – Polygon with exclusions"
---

<p>Math::Polygon::Surface – Polygon with exclusions</p> <h2>SYNOPSIS</h2>
<pre><code>  my $outer   = Math::Polygon-&gt;new( [1,2], [2,4], [5,7], [1,2] );
  my $surface = Math::Polygon::Surface-&gt;new($outer);</code></pre><h2>DESCRIPTION</h2>
<p>A surface is one polygon which represents the outer bounds of an array, plus optionally a list of polygons which represent exclusions from that outer polygon.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$any-&gt;<b>new</b>( [%options], [@polygons], %options )</dt> 
<dd>You may merge %options with @polygons. You may also use the &quot;outer&quot; and &quot;inner&quot; options. <p>Each polygon is a references to an ARRAY of points, each an ARRAY of X and Y, but better pass Math::Polygon objects.</p>  <pre> -Option--Default
  inner   []
  outer   undef
    </pre> </dd>
</dl> <dl> 
<dt>inner =&gt; \@polygons</dt> 
<dd>The inner @polygons, zero or more Math::Polygon objects.</dd> 
<dt>outer =&gt; $polygon</dt> 
<dd>The outer $polygon, a Math::Polygon.</dd>
</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>inner</b>()</dt> 
<dd>Returns a list (often empty) of inner polygons.</dd> 
<dt>$obj-&gt;<b>outer</b>()</dt> 
<dd>Returns the outer polygon.</dd>
</dl> <h3>Simple calculations</h3>
<dl> 
<dt><b>area</b>()</dt> 
<dd>Returns the area enclosed by the outer polygon, minus the areas of the inner polygons. See method <b>Math::Polygon::area()</b>.</dd> 
<dt>$obj-&gt;<b>bbox</b>()</dt> 
<dd>Returns a list with four elements: (xmin, ymin, xmax, ymax), which describe the bounding box of the surface, which is the bbox of the outer polygon. See method <b>Math::Polygon::bbox()</b>.</dd> 
<dt>$obj-&gt;<b>perimeter</b>()</dt> 
<dd>The length of the border: sums outer and inner perimeters. See method <b>Math::Polygon::perimeter()</b>.</dd>
</dl> <h3>Clipping</h3>
<dl> 
<dt>$obj-&gt;<b>fillClip1</b>($box)</dt> 
<dd>Clipping a polygon into rectangles can be done in various ways. With this algorithm, the parts of the polygon which are outside the $box are mapped on the borders. <p>All polygons are treated separately.</p> </dd> 
<dt>$obj-&gt;<b>lineClip</b>($box)</dt> 
<dd>Returned is a list of ARRAYS-OF-POINTS containing line pieces from the input surface. Lines from outer and inner polygons are undistinguishable. See method <b>Math::Polygon::lineClip()</b>.</dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Translate the surface structure into some string. Use Geo::WKT if you need a standardized format. <p>Returned is a single string possibly containing multiple lines. The first line is the outer, the other lines represent the inner polygons.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: surface requires outer polygon</dt> 
<dd>Cast by <b>new()</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Math-Polygon version 2.00, built on September 04, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2004-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
