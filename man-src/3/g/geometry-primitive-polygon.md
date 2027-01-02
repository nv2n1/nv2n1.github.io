---
title: "Geometry::Primitive::Polygon(3)"
name: "geometry-primitive-polygon"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-polygon/"
description: "Geometry::Primitive::Polygon – Closed shape with an arbitrary number of points."
---

<p>Geometry::Primitive::Polygon – Closed shape with an arbitrary number of points.</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Polygon represents a two dimensional figure bounded by a series of points that represent a closed path.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geometry::Primitive::Polygon;
  my $poly = Geometry::Primitive::Polygon-&gt;new;
  $poly-&gt;add_point($point1);
  $poly-&gt;add_point($point2);
  $poly-&gt;add_point($point3);
  # No need to close the path, it's handled automatically</code></pre><h2>ATTRIBUTES</h2> <h3>points</h3>
<p>Set/Get the arrayref of points that make up this Polygon.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Geometry::Primitive::Polygon</p> <h3>area</h3>
<p>Area of this polygon. Assumes it is non-self-intersecting.</p> <h3>add_point</h3>
<p>Add a point to this polygon.</p> <h3>clear_points</h3>
<p>Clears all points from this polygon.</p> <h3>point_count</h3>
<p>Returns the number of points that bound this polygon.</p> <h3>get_point</h3>
<p>Returns the point at the specified offset.</p> <h3>point_end</h3>
<p>Get the end point. Provided for Shape role.</p> <h3>point_start</h3>
<p>Get the start point. Provided for Shape role.</p> <h3>scale ($amount)</h3>
<p>Scale this this polygon by the supplied amount.</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
