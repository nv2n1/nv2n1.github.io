---
title: "Graphics::Primitive::Operation::Stroke(3)"
name: "graphics-primitive-operation-stroke"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-operation-stroke/"
description: "Graphics::Primitive::Operation::Stroke – Draw along a path"
---

<p>Graphics::Primitive::Operation::Stroke – Draw along a path</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Operation::Stroke represents a stroke operation to be performed on a path.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Operation::Stroke;
  my $stroke = Graphics::Primitive::Operation::Stroke-&gt;new;
  $stroke-&gt;brush-&gt;width(2);</code></pre><h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::Operation::Stroke. Uses a default Brush.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>brush</i></dt> 
<dd>Set/Get this Stroke's Brush</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
