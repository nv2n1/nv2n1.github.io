---
title: "Bio::Graphics::Glyph::three_letters(3)"
name: "bio-graphics-glyph-three_letters"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-three_letters/"
description: "Bio::Graphics::Glyph::three_letters – DAS-compatible package to use for drawing a line of groups of three letters"
---

<p>Bio::Graphics::Glyph::three_letters – DAS-compatible package to use for drawing a line of groups of three letters</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws groups of three letters separated by horizontal lines.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description                  Default
  ------      -----------                  -------
  -text       The three letters to show     &quot;CAG&quot;
  -width      Width of one letter group     20
  -interval   Interval between              10
              letter groups
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Vsevolod (Simon) Ilyushchenko &lt;simonf@cshl.edu&gt;.</p>
<p>Copyright (c) 2004 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
