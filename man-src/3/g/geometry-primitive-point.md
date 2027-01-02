---
title: "Geometry::Primitive::Point(3)"
name: "geometry-primitive-point"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-point/"
description: "Geometry::Primitive::Point – An XY coordinate"
---

<p>Geometry::Primitive::Point – An XY coordinate</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Point represents a location in two dimensional space.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geometry::Primitive::Point;
  my $point = Geometry::Primitive::Point-&gt;new({ x =&gt; 2, y =&gt; 0 });</code></pre><h2>ATTRIBUTES</h2> <h3>x</h3>
<p>Set/Get the X value.</p> <h3>y</h3>
<p>Set/Get the Y value.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Geometry::Primitive::Point.</p> <h3>equal_to</h3>
<p>Compares this point to another.</p> <h3>to_string</h3>
<p>Return this point as a string $x,$y</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
