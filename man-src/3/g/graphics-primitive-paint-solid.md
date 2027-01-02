---
title: "Graphics::Primitive::Paint::Solid(3)"
name: "graphics-primitive-paint-solid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-paint-solid/"
description: "Graphics::Primitive::Paint::Solid – Solid patch of color"
---

<p>Graphics::Primitive::Paint::Solid – Solid patch of color</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Paint::Solid represents a solid color.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Paint::Solid;
  my $solid = Graphics::Primitive::Solid-&gt;new;
  $solid-&gt;color(Graphics::Color::RGB-&gt;new(red =&gt; 1, green =&gt; 0, blue =&gt; 0));</code></pre><h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::Solid</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>color</i></dt> 
<dd>Get/Set the color of this solid</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
