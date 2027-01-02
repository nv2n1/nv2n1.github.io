---
title: "Geometry::Primitive::Arc(3)"
name: "geometry-primitive-arc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-arc/"
description: "Geometry::Primitive::Arc – Portion of the circumference of a Circle"
---

<p>Geometry::Primitive::Arc – Portion of the circumference of a Circle</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Arc represents a closed segment of a curve.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geometry::Primitive::Arc;
  my $arc = Geometry::Primitive::Arc-&gt;new(
      angle_start =&gt; 0,
      angle_end =&gt; 1.57079633,
      radius =&gt; 15
  );</code></pre><h2>ATTRIBUTES</h2> <h3>angle_start</h3>
<p>The starting angle for this arc in radians.</p> <h3>angle_end</h3>
<p>The ending angle for this arc in radians.</p> <h3>radius</h3>
<p>Returns the radius of the arc.</p> <h3>origin</h3>
<p>Set/Get the origin of this arc.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Geometry::Primitive::Arc</p> <h3>get_point_at_angle</h3>
<p>Given angle in radians returns the point at that angle on this arc. Returns undef if the angle falls outside this arc's range.</p> <h3>length</h3>
<p>Returns the length of this arc.</p> <h3>point_end</h3>
<p>Get the end point. Provided for Shape role.</p> <h3>point_start</h3>
<p>Get the start point. Provided for Shape role.</p> <h3>scale ($amount)</h3>
<p>Increases the radius by multiplying it by the supplied amount.</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
