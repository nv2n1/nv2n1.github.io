---
title: "Geometry::Primitive::Line(3)"
name: "geometry-primitive-line"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-line/"
description: "Geometry::Primitive::Line – A Line"
---

<p>Geometry::Primitive::Line – A Line</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Line represents a straight curve defined by two points.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geometry::Primitive::Line;
  my $line = Geometry::Primitive::Line-&gt;new();
  $line-&gt;start($point1);
  $line-&gt;end($point2);</code></pre><h2>ATTRIBUTES</h2> <h3>end</h3>
<p>Set/Get the end point of the line.</p> <h3>start</h3>
<p>Set/Get the start point of the line.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Geometry::Primitive::Line</p> <h3>contains_point</h3>
<p>Returns true if the supplied point is 'on' the line. Accepts either a point object or an x y pair.</p> <h3>grow</h3>
<p>Does nothing, as I'm not sure how. Patches or hints welcome.</p> <h3>is_parallel ($other_line)</h3>
<p>Returns true if the supplied line is parallel to this one.</p> <h3>is_perpendicular ($other_line)</h3>
<p>Returns true if the supplied line is perpendicular to this one.</p> <h3>length</h3>
<p>Get the length of the line.</p> <h3>point_end</h3>
<p>Get the end point. Provided for Shape role.</p> <h3>point_start</h3>
<p>Get the start point. Provided for Shape role.</p> <h3>scale</h3>
<p>Does nothing at the moment.</p> <h3>slope</h3>
<p>Get the slope of the line.</p> <h3>to_string</h3>
<p>Guess!</p> <h3>y_intercept</h3>
<p>Returns the Y intercept of this line.</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
