---
title: "Geometry::Primitive::Circle(3)"
name: "geometry-primitive-circle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-circle/"
description: "Geometry::Primitive::Circle – A Circle"
---

<p>Geometry::Primitive::Circle – A Circle</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Circle represents an ellipse with equal width and height.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geometry::Primitive::Circle;
  my $circle = Geometry::Primitive::Circle-&gt;new(
      radius =&gt; 15
  );
  print $circle-&gt;diameter;</code></pre><h2>ATTRIBUTES</h2> <h3>origin</h3>
<p>Set/Get the origin of this circle.</p> <h3>radius</h3>
<p>Set/Get the radius of this circle.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Geometry::Primitive::Circle</p> <h3>area</h3>
<p>Returns the area of this circle.</p> <h3>circumference</h3>
<p>Returns the circumference of this circle.</p> <h3>diameter</h3>
<p>Returns the diameter of this circle</p> <h3>scale ($amount)</h3>
<p>Returns a new circle whose radius is $amount times bigger than this one.</p> <h3>point_end</h3>
<p>Set/Get the &quot;end&quot; point of this cicle. Calls &quot;point_start&quot;.</p> <h3>point_start</h3>
<p>Set/Get the &quot;start&quot; point of this cicle. Returns the point at the circle's origin X coordinate and the origin Y coordinate + radius / 2.</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
