---
title: "Graphics::Primitive::TextBox(3)"
name: "graphics-primitive-textbox"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-textbox/"
description: "Graphics::Primitive::TextBox – Text component"
---

<p>Graphics::Primitive::TextBox – Text component</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::TextBox is a Component with text.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Font;
  use Graphics::Primitive::TextBox;
  my $tx = Graphics::Primitive::TextBox-&gt;new(
      font =&gt; Graphics::Primitive::Font-&gt;new(
          face =&gt; 'Myriad Pro',
          size =&gt; 12
      ),
      text =&gt; 'I am a textbox!'
  );</code></pre><h2>WARNING</h2>
<p>This component is likely to change drastically. Here be dragons.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::TextBox.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>angle</i></dt> 
<dd>The angle this text will be rotated.</dd> 
<dt><i>font</i></dt> 
<dd>Set this textbox's font</dd> 
<dt><i>horizontal_alignment</i></dt> 
<dd>Horizontal alignment. See Graphics::Primitive::Aligned.</dd> 
<dt><i>text</i></dt> 
<dd>Set this textbox's text.</dd> 
<dt><i>vertical_alignment</i></dt> 
<dd>Vertical alignment. See Graphics::Primitive::Aligned.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
