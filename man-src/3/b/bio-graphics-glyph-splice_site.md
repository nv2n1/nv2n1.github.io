---
title: "Bio::Graphics::Glyph::splice_site(3)"
name: "bio-graphics-glyph-splice_site"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-splice_site/"
description: "Bio::Graphics::Glyph::splice_site – The \"splice_site\" glyph"
---

<p>Bio::Graphics::Glyph::splice_site – The &quot;splice_site&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph was designed to show an inverted &quot;L&quot; representing splice donors and acceptors. The vertical part of the L points downwards and is positioned in the center of the range (even if the range is quite large).</p>
<p>In addition to the usual glyph options, this glyph recognizes:</p>

<pre>   Option            Value              Description
   ------            -----              -----------
   direction         &quot;left&quot; or &quot;right&quot;  direction the short part of the L
                                        points
   height_fraction   0.0 - 1.0          fractional height of the glyph,
                                        usually a callback that uses the
                                        feature's score to determine its
                                        height
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::chromosome, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Xiaokang Pan &lt;pan@cshl.org&gt;</p>
<p>Copyright (c) 2001 BDGP</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
