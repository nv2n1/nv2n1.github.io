---
title: "Bio::Graphics::Glyph::broken_line(3)"
name: "bio-graphics-glyph-broken_line"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-broken_line/"
description: "Bio::Graphics::Glyph::broken_line – The \"broken line\" glyph"
---

<p>Bio::Graphics::Glyph::broken_line – The &quot;broken line&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws a straight line whose segment is shifted (&quot;sheared&quot;) up or down. There can be an optional &quot;break&quot; (two diagonal lines passing between the main line and its segment). Either the left or the right side of the main line can be absent. The line can be of fixed size or extend to take up all available space.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description                  Default
  ------      -----------                  -------
  -draw_beak Whether to draw the 'break'.       1
  -shear    Vertical distance between           5
                        the main line and the segment
  -shear_up Whether to shift the segment        1
                                up or down (1 or 0)
  -break        Width of the break in the line  8
  -extend       Whether to extend the line or   1 
                        to keep the length fixed (1 or 0) 
  -size         Total length of the line and   30 
                        the break, if extend is 0
  -omit_left    Whether to omit the left        0
                        half of the main line
  -omit_right   Whether to omit the right       0
                        half of the main line
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Vsevolod (Simon) Ilyushchenko &lt;simonf@cshl.edu&gt;.</p>
<p>Copyright (c) 2004 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
