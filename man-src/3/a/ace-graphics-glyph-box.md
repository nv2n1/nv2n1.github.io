---
title: "Ace::Graphics::Glyph::box(3)"
name: "ace-graphics-glyph-box"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph-box/"
description: "Ace::Graphics::Glyph::box – The \"box\" glyph"
---

<p>Ace::Graphics::Glyph::box – The &quot;box&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Ace::Graphics::Panel&gt; and L&lt;Ace::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This is the most basic glyph. It draws a filled box and optionally a label.</p> <h3>OPTIONS</h3>
<p>The following options are standard among all Glyphs. See individual glyph pages for more options.</p>

<pre>  Option      Description               Default
  ------      -----------               -------
  -fgcolor    Foreground color          black
  -outlinecolor                         black
              Synonym for -fgcolor
  -bgcolor    Background color          white
  -fillcolor  Interior color of filled  turquoise
              images
  -linewidth  Width of lines drawn by   1
                    glyph
  -height     Height of glyph           10
  -font       Glyph font                gdSmallFont
  -label      Whether to draw a label   false
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
