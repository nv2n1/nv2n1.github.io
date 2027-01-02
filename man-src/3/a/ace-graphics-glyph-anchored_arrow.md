---
title: "Ace::Graphics::Glyph::anchored_arrow(3)"
name: "ace-graphics-glyph-anchored_arrow"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph-anchored_arrow/"
description: "Ace::Graphics::Glyph::anchored_arrow – The \"anchored_arrow\" glyph"
---

<p>Ace::Graphics::Glyph::anchored_arrow – The &quot;anchored_arrow&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Ace::Graphics::Panel&gt; and L&lt;Ace::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws an arrowhead which is anchored at one or both ends (has a vertical base) or has one or more arrowheads. The arrowheads indicate that the feature does not end at the edge of the picture, but continues. For example:</p>

<pre>    |-----------------------------|          both ends in picture
 &lt;----------------------|                    left end off picture
         |----------------------------&gt;      right end off picture
 &lt;------------------------------------&gt;      both ends off picture
</pre> <h3>OPTIONS</h3>
<p>In addition to the standard options, this glyph recognizes the following:</p>

<pre>  Option         Description                Default
  -tick          draw a scale               0
  -rel_coords    use relative coordinates   false
                 for scale
</pre>
<p>The argument for b&lt;-tick&gt; is an integer between 0 and 2 and has the same interpretation as the b&lt;-tick&gt; option in Ace::Graphics::Glyph::arrow.</p>
<p>If b&lt;-rel_coords&gt; is set to a true value, then the scale drawn on the glyph will be in relative (1-based) coordinates relative to the beginning of the glyph.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
