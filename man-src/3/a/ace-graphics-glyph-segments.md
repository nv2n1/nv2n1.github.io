---
title: "Ace::Graphics::Glyph::segments(3)"
name: "ace-graphics-glyph-segments"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph-segments/"
description: "Ace::Graphics::Glyph::segments – The \"discontinuous segments\" glyph"
---

<p>Ace::Graphics::Glyph::segments – The &quot;discontinuous segments&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Ace::Graphics::Panel&gt; and L&lt;Ace::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws a sequence feature that consists of multiple discontinuous segments, such as the exons on a transcript or a gapped alignment. The representation is a series of filled rectangles connected by line segments.</p>
<p>The features passed to it must either respond to the Bio::SequenceFeatureI-style <b>subSeqFeatures()</b> method, or the AcePerl/Das-style <b>segments()</b> or <b>merged_segments()</b> methods.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, this glyph recognizes the b&lt;-stranded&gt; argument. If b&lt;-stranded&gt; is true and the feature is an alignment (has the <b>target()</b> method) then the glyph will draw little arrows in the segment boxes to indicate the direction of the alignment.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
