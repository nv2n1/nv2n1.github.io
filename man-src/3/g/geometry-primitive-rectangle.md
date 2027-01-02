---
title: "Geometry::Primitive::Rectangle(3)"
name: "geometry-primitive-rectangle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-rectangle/"
description: "Geometry::Primitive::Rectangle – 4 sided polygon"
---

<p>Geometry::Primitive::Rectangle – 4 sided polygon</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Rectangle a space defined by a point, a width and a height.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geometry::Primitive::Rectangle;
  my $poly = Geometry::Primitive::Rectangle-&gt;new();
  $poly-&gt;add_point($point1);
  $poly-&gt;height(100);
  $poly-&gt;width(100);</code></pre><h2>ATTRIBUTES</h2> <h3>height</h3>
<p>Set/Get the height of this Rectangle.</p> <h3>origin</h3>
<p>Set/Get the origin of this rectangle.</p> <h3>width</h3>
<p>Set/Get the width of this Rectangle.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Geometry::Primitive::Rectangle</p> <h3>area</h3>
<p>Returns the area of this rectangle.</p> <h3>get_points</h3>
<p>Get the points that make up this Rectangle.</p> <h3>point_end</h3>
<p>Get the end point. Returns the origin. Provided for Shape role.</p> <h3>point_start</h3>
<p>Get the start point. Returns the origin. Provided for Shape role.</p> <h3>scale ($amount)</h3>
<p>Scales the hieght and width of this rectangle by the amount specified.</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
