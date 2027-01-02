---
title: "Ace::Graphics::Glyph::arrow(3)"
name: "ace-graphics-glyph-arrow"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph-arrow/"
description: "Ace::Graphics::Glyph::arrow – The \"arrow\" glyph"
---

<p>Ace::Graphics::Glyph::arrow – The &quot;arrow&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Ace::Graphics::Panel&gt; and L&lt;Ace::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws arrows. Depending on options, the arrows can be labeled, be oriented vertically or horizontally, or can contain major and minor ticks suitable for use as a scale.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description               Default
  ------      -----------               -------
  -tick       Whether to draw major       0
              and minor ticks.
              0 = no ticks
              1 = major ticks
              2 = minor ticks
  -parallel   Whether to draw the arrow   true
              parallel to the sequence
              or perpendicular to it.
  -northeast  Whether to draw the         true
              north or east arrowhead
              (depending on orientation)
  -southwest  Whether to draw the         true
              south or west arrowhead
              (depending on orientation)
</pre>
<p>Set -parallel to false to display a point-like feature such as a polymorphism, or to indicate an important location. If the feature start == end, then the glyph will draw a single arrow at the designated location:</p>

<pre>       ^
       |
</pre>
<p>Otherwise, there will be two arrows at the start and end:</p>

<pre>       ^              ^
       |              |
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
