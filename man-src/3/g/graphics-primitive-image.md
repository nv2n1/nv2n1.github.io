---
title: "Graphics::Primitive::Image(3)"
name: "graphics-primitive-image"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-image/"
description: "Graphics::Primitive::Image – Image component"
---

<p>Graphics::Primitive::Image – Image component</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Image is a Component that displays in image.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Image;
  my $img = Graphics::Primitive::Image-&gt;new(
      image =&gt; '/path/to/filename'
  );</code></pre><h2>WARNING</h2>
<p><b>THIS COMPONENT IS EXPERIMENTAL.</b></p> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::Image.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>horizontal_alignment</i></dt> 
<dd>Set/Get the horizontal alignment of this component's image.</dd> 
<dt><i>image</i></dt> 
<dd>Set/Get the filename of this components image.</dd> 
<dt><i>vertical_alignment</i></dt> 
<dd>Set/Get the vertical alignment of this component's image.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
