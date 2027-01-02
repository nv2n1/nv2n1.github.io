---
title: "Bio::Graphics::Glyph::heat_map_ideogram(3)"
name: "bio-graphics-glyph-heat_map_ideogram"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-heat_map_ideogram/"
description: "Bio::Graphics::Glyph::heat_map_ideogram – The \"heat_map_ideogram\" glyph"
---

<p>Bio::Graphics::Glyph::heat_map_ideogram – The &quot;heat_map_ideogram&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws a chromosome ideogram using scored features instead of cytobands. It is a hybrid of the heat_map and ideograms glyphs and accepts options for both. A typical usage would be to pair this glyph with an aggregator that groups scored features such as blast hits or gene_density bins, etc with a centromere. The result is a chromosome ideogram that has bands whose colors vary porportionate to the feature score.</p> <h3>OPTIONS</h3>
<p>See Bio::Graphics::Glyph for a full explanation of standard options.</p>
<p>See Bio::Graphics::Glyph::heat_map for an explanation of heat_map options.</p>
<p>See Bio::Graphics::Glyph::ideogram for an explanation of ideogram options.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Sheldon McKay &lt;mckays@cshl.edu&gt;</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
