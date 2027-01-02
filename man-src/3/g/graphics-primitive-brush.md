---
title: "Graphics::Primitive::Brush(3)"
name: "graphics-primitive-brush"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-brush/"
description: "Graphics::Primitive::Brush – Description of a stroke"
---

<p>Graphics::Primitive::Brush – Description of a stroke</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Brush represents the visible trace of 'ink' along a path.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Brush;
  my $stroke = Graphics::Primitive::Brush-&gt;new({
    line_cap =&gt; 'round',
    line_join =&gt; 'miter',
    width =&gt; 2
  });</code></pre><h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::Brush. Defaults to a width of 1, a line_cap 'butt' and a line_join of 'miter'.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>color</i></dt> 
<dd>Set/Get this brush's color.</dd> 
<dt><i>dash_pattern</i></dt> 
<dd>Set/Get the dash pattern. A dash pattern is an arrayref of numbers representing the lengths of the various line segments of the dash. Even numbered elements are considered opaque and odd elements are transparent.</dd> 
<dt><i>derive</i></dt> 
<dd>Clone this brush but change one or more of it's attributes by passing in a hashref of options:  <pre>  my $new = $brush-&gt;derive({ attr =&gt; $newvalue });
    </pre> <p>The returned font will be identical to the cloned one, save the attributes specified.</p> </dd> 
<dt><i>equal_to ($other)</i></dt> 
<dd>Returns 1 if this brush is equal to the supplied one, else returns 0.</dd> 
<dt><i>line_cap</i></dt> 
<dd>Set/Get the line_cap of this stroke. Valid values are butt, round and square.</dd> 
<dt><i>line_join</i></dt> 
<dd>Set/Get the line_join of this stroke. Valid values are miter, round and bevel.</dd> 
<dt><i>not_equal_to ($other)</i></dt> 
<dd>Opposite of equal_to.</dd> 
<dt><i>width</i></dt> 
<dd>Set/Get the width of this stroke. Defaults to 1</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
