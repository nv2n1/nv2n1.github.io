---
title: "Bio::Graphics::Glyph::two_bolts(3)"
name: "bio-graphics-glyph-two_bolts"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-two_bolts/"
description: "Bio::Graphics::Glyph::two_bolts – The \"two bolts\" glyph"
---

<p>Bio::Graphics::Glyph::two_bolts – The &quot;two bolts&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws two &quot;bolts&quot; on a line. They look like this;</p>
<p>--------/\/\/\-- --/\/\/\--------</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description                  Default
  ------      -----------                  -------
  -bolt_height  Height of the bolt          10
  -bolt_length  Length of the bolt          20
  -bolt_color   Color of the bolt           red
  -remainder_length
                Length of the short line    10
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Vsevolod (Simon) Ilyushchenko &lt;simonf@cshl.edu&gt;.</p>
<p>Copyright (c) 2004 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
