---
title: "Ace::Graphics::Glyph::transcript(3)"
name: "ace-graphics-glyph-transcript"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph-transcript/"
description: "Ace::Graphics::Glyph::transcript – The \"gene\" glyph"
---

<p>Ace::Graphics::Glyph::transcript – The &quot;gene&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Ace::Graphics::Panel&gt; and L&lt;Ace::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws a series of filled rectangles connected by up-angled connectors or &quot;hats&quot;. The rectangles indicate exons; the hats are introns. The direction of transcription is indicated by a small arrow at the end of the glyph, rightward for the + strand.</p>
<p>The feature must respond to the <b>exons()</b> and optionally <b>introns()</b> methods, or it will default to the generic display. Implied introns (not returned by the <b>introns()</b> method) are drawn in a contrasting color to explicit introns.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific option is recognized:</p>

<pre>  Option                Description                    Default
  ------                -----------                    -------
  -implied_intron_color The color to use for gaps      gray
                        not returned by the introns()
                        method.
  -draw_arrow           Whether to draw arrowhead      true
                        indicating direction of
                        transcription.
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
