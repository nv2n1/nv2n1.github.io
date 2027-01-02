---
title: "Geometry::Primitive::Bezier(3)"
name: "geometry-primitive-bezier"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-bezier/"
description: "Geometry::Primitive::Bezier – Cubic Bézier Curve"
---

<p>Geometry::Primitive::Bezier – Cubic Bézier Curve</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Bezier represents a cubic Bézier curve.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geometry::Primitive::Bezier;
  my $line = Geometry::Primitive::Bezier-&gt;new(
      start =&gt; $point1,
      control1 =&gt; $point2,
      control2 =&gt; $point3,
      end =&gt; $point4
  );</code></pre><h2>ATTRIBUTES</h2> <h3>control1</h3>
<p>Set/Get the first control point of the curve.</p> <h3>control2</h3>
<p>Set/Get the second control point of the curve.</p> <h3>end</h3>
<p>Set/Get the end point of the curve.</p> <h3>start</h3>
<p>Set/Get the start point of the line.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Geometry::Primitive::Bezier</p> <h3>grow</h3>
<p>Does nothing, as I'm not sure how. Patches or hints welcome.</p> <h3>point_end</h3>
<p>Get the end point. Provided for Shape role.</p> <h3>point_start</h3>
<p>Get the start point. Provided for Shape role.</p> <h3>scale</h3>
<p>Scales this curve by the amount provided. Multiplies each coordinate by the amount.</p> <h3>to_string</h3>
<p>Guess!</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
