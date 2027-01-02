---
title: "Graphics::Color::Equal(3)"
name: "graphics-color-equal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-color-equal/"
description: "Graphics::Color::Equal – Moose equality role"
---

<p>Graphics::Color::Equal – Moose equality role</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>  package Graphics::Color::Foo;
  use Moose;
  with 'Graphics::Color::Equal';
  sub equal_to {
      my ($self, $other) = @_;
      
      # compare and return!
  }</code></pre><h2>DESCRIPTION</h2>
<p>Graphics::Color::Equal is a Moose role for equality.</p> <h2>METHODS</h2> <h3>equal_to</h3>
<p>Implement this.</p> <h3>not_equal_to</h3>
<p>Provided you implement &quot;equal_to&quot;, this will be implemented for you!</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Cold Hard Code, LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
