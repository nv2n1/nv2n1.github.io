---
title: "Geometry::Primitive::Dimension(3)"
name: "geometry-primitive-dimension"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-dimension/"
description: "Geometry::Primitive::Dimension – A width and height"
---

<p>Geometry::Primitive::Dimension – A width and height</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Dimension encapsulates a height and width.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geometry::Primitive::Dimension;
  my $point = Geometry::Primitive::Dimeions-&gt;new(width =&gt; 100, height =&gt; 100);</code></pre><h2>ATTRIBUTES</h2> <h3>height</h3>
<p>Set/Get the height value.</p> <h3>width</h3>
<p>Set/Get the width value.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Geometry::Primitive::Point.</p> <h3>equal_to</h3>
<p>Compares this dimesion to another.</p> <h3>to_string</h3>
<p>Return this dimesion as a string $widthx$height</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
