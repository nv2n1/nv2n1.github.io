---
title: "Graphics::Primitive::Font(3)"
name: "graphics-primitive-font"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-font/"
description: "Graphics::Primitive::Font – Text styling"
---

<p>Graphics::Primitive::Font – Text styling</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Font represents the various options that are available when rendering text. The options here may or may not have an effect on your rendering. They represent a cross-section of the features provided by various drivers. Setting them should <b>not</b> break anything, but may not have an effect if the driver doesn't understand the option.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Font;
  my $font = Graphics::Primitive::Font-&gt;new({
    family =&gt; 'Arial',
    size =&gt; 12,
    slant =&gt; 'normal'
  });</code></pre><h2>METHODS</h2> <h3>Constructor</h3> <h2>Attributes</h2> <h3>antialias_modes</h3>
<p>Set the antialiasing mode for this font. Possible values are default, none, gray and subpixel.</p> <h3>family</h3>
<p>Set this font's family.</p> <h3>hint_metrics</h3>
<p>Controls whether to hint font metrics. Hinting means quantizing them so that they are integer values in device space. This improves the consistency of letter and line spacing, however it also means that text will be laid out differently at different zoom factors. May not be supported by all drivers.</p> <h3>hint_style</h3>
<p>Set the the type of hinting to do on font outlines. Hinting is the process of fitting outlines to the pixel grid in order to improve the appearance of the result. Since hinting outlines involves distorting them, it also reduces the faithfulness to the original outline shapes. Not all of the outline hinting styles are supported by all drivers. Options are default, none, slight, medium and full.</p> <h3>size</h3>
<p>Set/Get the size of this font.</p> <h3>slant</h3>
<p>Set/Get the slant of this font. Valid values are normal, italic and oblique.</p> <h3>subpixel_order</h3>
<p>Set the order of color elements within each pixel on the display device when rendering with subpixel antialiasing. Value values are default, rgb, bgr, vrgb and vbgr.</p> <h3>variant</h3>
<p>Set/Get the variant of this font. Valid values are normal or small-caps.</p> <h3>weight</h3>
<p>Set/Get the weight of this font. Value valies are normal and bold.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Graphics::Primitive::Font.</p> <h3>derive</h3>
<p>Clone this font but change one or more of it's attributes by passing in a hashref of options:</p>

<pre>  my $new = $font-&gt;derive({ attr =&gt; $newvalue });
</pre>
<p>The returned font will be identical to the cloned one, save the attributes specified.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
