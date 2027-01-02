---
title: "Ace::Graphics::GlyphFactory(3)"
name: "ace-graphics-glyphfactory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyphfactory/"
description: "Ace::Graphics::GlyphFactory – Create Ace::Graphics::Glyphs"
---

<p>Ace::Graphics::GlyphFactory – Create Ace::Graphics::Glyphs</p> <h2>SYNOPSIS</h2>
<pre><code>  use Ace::Graphics::GlyphFactory;
  my $factory = Ace::Graphics::GlyphFactory($glyph_name,@options);</code></pre><h2>DESCRIPTION</h2>
<p>The Ace::Graphics::GlyphFactory class is used internally by Ace::Graphics::Track and Ace::Graphics::Glyph to hold the options pertaining to a set of related glyphs and creating them on demand. This class is not ordinarily useful to the end-developer.</p> <h2>METHODS</h2>
<p>This section describes the class and object methods for Ace::Graphics::GlyphFactory.</p> <h3>CONSTRUCTORS</h3>
<p>There is only one constructor, the <b>new()</b> method. It is ordinarily called by Ace::Graphics::Track, in the <b>make_factory()</b> subroutine.</p>
<dl> 
<dt>$factory = Ace::Graphics::GlyphFactory-&gt;new($glyph_name,@options)</dt> 
<dd>The <b>new()</b> method creates a new factory object. The object will create glyphs of type $glyph_name, and using the options specified in @options. Generic options are described in Ace::Graphics::Panel, and specific options are described in each of the Ace::Graphics::Glyph::* manual pages.</dd>
</dl> <h3>OBJECT METHODS</h3>
<p>Once a track is created, the following methods can be invoked:</p>
<dl> 
<dt>$glyph = $factory-&gt;glyph($feature)</dt> 
<dd>Given a sequence feature, creates an Ace::Graphics::Glyph object to display it. The various attributes of the glyph are set from the options provided at factory creation time.</dd> 
<dt>$option = $factory-&gt;option($option_name [,$new_option])</dt> 
<dd>Given an option name, returns its value. If a second argument is provided, sets the option to the new value and returns its previous one.</dd> 
<dt>$index = $factory-&gt;fgcolor</dt> 
<dd>Returns the desired foreground color for the glyphs in the form of an GD::Image color index. This may be the one of the special colors gdBrushed and gdStyled. This is only useful while the enclosing Ace::Graphics::Panel object is rendering the object. In other contexts it returns undef.</dd> 
<dt>$scale = $factory-&gt;scale([$scale])</dt> 
<dd>Get or set the scale, in pixels/bp, for the glyph. This is ordinarily set by the Ace::Graphics::Track object just prior to rendering, and called by each glyphs' <b>map_pt()</b> method when performing the rendering.</dd> 
<dt>$color = $factory-&gt;bgcolor([$color])</dt> 
<dd>Get or set the background color for the glyphs.</dd> 
<dt>$color = $factory-&gt;fillcolor([$color])</dt> 
<dd>Get or set the fill color for the glyphs.</dd> 
<dt>$font = $factory-&gt;font([$font])</dt> 
<dd>Get or set the font to use for rendering the glyph.</dd> 
<dt>$color = $factory-&gt;fontcolor</dt> 
<dd>Get the color for the font (to set it, use <b>fgcolor()</b>). This is subtly different from <b>fgcolor()</b> itself, because it will never return a styled color, such as gdBrushed.</dd> 
<dt>$panel = $factory-&gt;panel([$panel])</dt> 
<dd>Get or set the panel that contains the GD::Image object used by this factory.</dd> 
<dt>$index = $factory-&gt;translate($color)</dt> 
 
<dt>@rgb = $factory-&gt;rgb($index)</dt> 
<dd>These are convenience procedures that are passed through to the enclosing Panel object and have the same effect as the like-named methods in that class. See Ace::Graphics::Panel.</dd>
</dl> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
