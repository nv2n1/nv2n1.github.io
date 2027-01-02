---
title: "Geometry::Primitive::Equal(3)"
name: "geometry-primitive-equal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive-equal/"
description: "Geometry::Primitive::Equal – Equality Role"
---

<p>Geometry::Primitive::Equal – Equality Role</p> <h2>DESCRIPTION</h2>
<p>Geometry::Primitive::Equal is a Moose role for equality.</p> <h2>SYNOPSIS</h2>
<pre><code>  with 'Geometry::Primitive::Equal';
  sub equal_to {
      my ($self, $other) = @_;
      
      # compare and return!
  }</code></pre><h2>METHODS</h2> <h3>equal_to</h3>
<p>Implement this.</p> <h3>not_equal_to</h3>
<p>Provided you implement &quot;equal_to&quot;, this will be implemented for you!</p> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
