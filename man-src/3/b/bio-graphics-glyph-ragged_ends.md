---
title: "Bio::Graphics::Glyph::ragged_ends(3)"
name: "bio-graphics-glyph-ragged_ends"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-ragged_ends/"
description: "Bio::Graphics::Glyph::ragged_ends – The \"ragged ends\" glyph"
---

<p>Bio::Graphics::Glyph::ragged_ends – The &quot;ragged ends&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This is identical to the &quot;box&quot; glyph except that it will draw the subparts of features that contain subfeatures. The subparts are not connected -- use the &quot;segments&quot; glyph for that. &quot;Generic&quot; is the default glyph used when not otherwise specified.</p> <h3>OPTIONS</h3>
<p>This glyph provides two extra options to control whether the right and/or left ends of the drawn box are to be drawn &quot;raggedly&quot; with zigzags instead of vertical lines.</p>

<pre>  Option        Values    Default
  -raggedleft    0 | 1       1
  -raggedright   0 | 1       1
  -zig           &gt; 3         4
  -zag           &gt; 3         4
</pre>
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
  -pad_top      Top padding                    0
  -pad_bottom   Bottom padding                 0
  -label        Whether to draw a label        0 (false)
  -description  Whether to draw a description  0 (false)
  -strand_arrow Whether to indicate            0 (false)
                 strandedness
  -hilite       Highlight color                undef (no color)
</pre>
<p>-pad_top and -pad_bottom allow you to insert some blank space between the glyph's boundary and its contents. This is useful if you are changing the glyph's height dynamically based on its feature's score.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::Graphics::Glyph::xyplot, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Aaron J Mackey &lt;amackey@pcbi.upenn.edu&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
