---
title: "Bio::Graphics::Glyph::alignment(3)"
name: "bio-graphics-glyph-alignment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-alignment/"
description: "Bio::Graphics::Glyph::alignment – The \"alignment\" glyph"
---

<p>Bio::Graphics::Glyph::alignment – The &quot;alignment&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This is identical to the &quot;graded_segments&quot; glyph, and is used for drawing features that consist of discontinuous segments. The color intensity of each segment is proportionate to the score.</p> <h3>OPTIONS</h3>
<p>The following options are standard among all Glyphs. See Bio::Graphics::Glyph for a full explanation.</p>

<pre>  Option      Description                      Default
  ------      -----------                      -------
  -fgcolor      Foreground color               black
  -outlinecolor Synonym for -fgcolor
  -bgcolor      Background color               turquoise
  -fillcolor    Synonym for -bgcolor
  -linewidth    Line width                     1
  -height       Height of glyph                10
  -font         Glyph font                     gdSmallFont
  -connector    Connector type                 0 (false)
  -connector_color
                Connector color                black
  -label        Whether to draw a label        0 (false)
  -description  Whether to draw a description  0 (false)
  -strand_arrow Whether to indicate            0 (false)
                 strandedness
  -hilite       Highlight color                undef (no color)
</pre>
<p>In addition, the alignment glyph recognizes the following glyph-specific options:</p>

<pre>  Option      Description                  Default
  ------      -----------                  -------
  -max_score  Maximum value of the         Calculated
              feature's &quot;score&quot; attribute
  -min_score  Minimum value of the         Calculated
              feature's &quot;score&quot; attribute
</pre>
<p>If max_score and min_score are not specified, then the glyph will calculate the local maximum and minimum scores at run time.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Allen Day &lt;day@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
