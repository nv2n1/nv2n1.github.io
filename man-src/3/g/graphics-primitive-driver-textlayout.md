---
title: "Graphics::Primitive::Driver::TextLayout(3)"
name: "graphics-primitive-driver-textlayout"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-driver-textlayout/"
description: "Graphics::Primitive::Driver::TextLayout – TextLayout role"
---

<p>Graphics::Primitive::Driver::TextLayout – TextLayout role</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Driver::TextLayout is a role for Driver text layout engines.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyLayout;
    use Moose;
    with 'Graphics::Primitive::Driver::TextLayout';
    ...</code></pre><h2>METHODS</h2>
<dl> 
<dt><i>component</i></dt> 
<dd>Set/Get the component from which to draw layout information.</dd> 
<dt><i>height</i></dt> 
<dd>Set/Get this layout's height</dd> 
<dt><i>slice</i></dt> 
<dd>Implemented by role consumer. Given an offset and an optional size, returns a TextBox containing lines from this layout that come as close to $size without exceeding it. This method is provided to allow incremental rendering of text. For example, if you have a series of containers 80 units high, you might write code like this:  <pre>  for(my $i = 0; $i &lt; 3; $i++) {
      $textbox = $layout-&gt;slice($i * 80, 80);
      # render the text
  }
    </pre> </dd> 
<dt><i>width</i></dt> 
<dd>Set/Get this layout's width. Defaults to the width of the component supplied.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
