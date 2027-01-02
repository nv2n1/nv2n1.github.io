---
title: "Graphics::Primitive::Operation::Fill(3)"
name: "graphics-primitive-operation-fill"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-operation-fill/"
description: "Graphics::Primitive::Operation::Fill – Paint inside a path"
---

<p>Graphics::Primitive::Operation::Fill – Paint inside a path</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Operation::Fill represents a fill operation to be performed on a path.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Operation::Fill;
  my $fill = Graphics::Primitive::Operation::Fill-&gt;new;
  $fill-&gt;paint(Graphics::Primitive::Paint::Solid-&gt;new);</code></pre><h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::Operation::Fill.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>paint</i></dt> 
<dd>Set/Get the Paint to use for this fill.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
