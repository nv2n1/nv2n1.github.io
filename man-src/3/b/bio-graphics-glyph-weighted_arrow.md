---
title: "Bio::Graphics::Glyph::weighted_arrow(3)"
name: "bio-graphics-glyph-weighted_arrow"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-weighted_arrow/"
description: "Bio::Graphics::Glyph::weighted_arrow – The \"weighted arrow\" glyph"
---

<p>Bio::Graphics::Glyph::weighted_arrow – The &quot;weighted arrow&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws an arrow which has is &quot;weighted&quot; by a square on the left side of the glyph or a &quot;weight&quot; and a vertical line, but no arrow on its right side. The arrow/line is drawn with the foreground color, the square - with the background color.</p>
<p>The first mode is the default. To get the second mode, specify the &quot;left_alignment 0&quot; option.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description                  Default
  ------      -----------                  -------
  -weight_size
              Size of the square            8
  -length     Length of the arrow           20
  -left_alignment
              Whether the glyph is drawn    1
              on the left or on the right
              side of the available space.
  -height     Standard option, but          10
              important here
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Vsevolod (Simon) Ilyushchenko &lt;simonf@cshl.edu&gt;.</p>
<p>Copyright (c) 2004 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
