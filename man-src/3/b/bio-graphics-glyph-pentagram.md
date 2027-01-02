---
title: "Bio::Graphics::Glyph::pentagram(3)"
name: "bio-graphics-glyph-pentagram"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-pentagram/"
description: "Bio::Graphics::Glyph::pentagram – The \"pentagram\" glyph"
---

<p>Bio::Graphics::Glyph::pentagram – The &quot;pentagram&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws a pentagram with the sharp angle pointing right or,if the 'inverted' option is set to 1, an &quot;inverted&quot; pentagram (with the sharp angle pointing inwards, not outwards). There may be an optional text above the glyph.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description                  Default
  ------      -----------                  -------
  -size       Width and height of the       20
              glyph
  -text       Text to show                  none
  -text_pad_x Number of pixels between        0
              the left edge of the glyph
              and the start of text
  -text_pad_x Number of pixels between        3
              the pentagram
              and the text
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Vsevolod (Simon) Ilyushchenko &lt;simonf@cshl.edu&gt;.</p>
<p>Copyright (c) 2004 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
