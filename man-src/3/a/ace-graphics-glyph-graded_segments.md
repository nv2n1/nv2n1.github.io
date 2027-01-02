---
title: "Ace::Graphics::Glyph::graded_segments(3)"
name: "ace-graphics-glyph-graded_segments"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph-graded_segments/"
description: "Ace::Graphics::Glyph::graded_segments – The \"color-coded segments\" glyph"
---

<p>Ace::Graphics::Glyph::graded_segments – The &quot;color-coded segments&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Ace::Graphics::Glyph::segments&gt;, L&lt;Ace::Graphics::Panel&gt; and L&lt;Ace::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This is identical to the segments glyph, except that the intensity of each segment is proportional to the score of the segment. The maximum score is taken from the configuration variable max_score. If not provided, the maximum-scoring segment will be used.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, this glyph recognizes the b&lt;-max_score&gt; argument.</p> <h2>BUGS</h2>
<p>Although descended from the segments glyph, this glyph cannot show the orientation of the segment.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
