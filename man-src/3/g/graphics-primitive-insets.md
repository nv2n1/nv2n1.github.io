---
title: "Graphics::Primitive::Insets(3)"
name: "graphics-primitive-insets"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-insets/"
description: "Graphics::Primitive::Insets – Space between things"
---

<p>Graphics::Primitive::Insets – Space between things</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Insets represents the amount of space that surrounds something. This object can be used to represent either padding or margins (in the CSS sense, one being inside the bounding box, the other being outside)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Insets;
  my $insets = Graphics::Primitive::Insets-&gt;new({
    top     =&gt; 5,
    bottom  =&gt; 5,
    left    =&gt; 5,
    right   =&gt; 5
  });</code></pre><h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::Insets.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>as_array</i></dt> 
<dd>Return these insets as an array in the form of top, right, bottom and left.</dd> 
<dt><i>bottom</i></dt> 
<dd>Set/Get the inset from the bottom.</dd> 
<dt><i>equal_to</i></dt> 
<dd>Determine if these Insets are equal to another.</dd> 
<dt><i>left</i></dt> 
<dd>Set/Get the inset from the left.</dd> 
<dt><i>right</i></dt> 
<dd>Set/Get the inset from the right.</dd> 
<dt><i>top</i></dt> 
<dd>Set/Get the inset from the top.</dd> 
<dt><i>zero</i></dt> 
<dd>Sets all the insets (top, left, bottom, right) to 0.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
