---
title: "Geometry::Primitive::Ellipse(3)"
name: "geometry-primitive-ellipse"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-ellipse/"
description: "Geometry::Primitive::Ellipse – An Ellipse"
---

<p>Geometry::Primitive::Ellipse – An Ellipse</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Ellipse represents an elliptical conic section.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geometry::Primitive::Ellipse;
  my $ellipse = Geometry::Primitive::Ellipse-&gt;new(
      width =&gt; 15,
      height =&gt; 10
  );
  print $ellipse-&gt;area;</code></pre><h2>ATTRIBUTES</h2> <h3>height</h3>
<p>Set/Get the height of this ellipse.</p> <h3>origin</h3>
<p>Set/Get the origin of this ellipse.</p> <h3>width</h3>
<p>Set/Get the width of this ellipse.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Geometry::Primitive::Ellipse</p> <h3>area</h3>
<p>Returns the area of this ellipse.</p> <h3>point_end</h3>
<p>Gets the &quot;end&quot; point for this Ellipse. Same as &quot;point_start&quot;.</p> <h3>point_start</h3>
<p>Get the point that &quot;starts&quot; this Ellipse. Returns the a point where the X coordinate is the Ellipse origin X and the origin Y + height / 2.</p> <h3>scale ($amount)</h3>
<p>Returns a new ellipse whose radius is $amount times bigger than this one.</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
