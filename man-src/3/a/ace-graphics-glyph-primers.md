---
title: "Ace::Graphics::Glyph::primers(3)"
name: "ace-graphics-glyph-primers"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph-primers/"
description: "Ace::Graphics::Glyph::primers – The \"STS primers\" glyph"
---

<p>Ace::Graphics::Glyph::primers – The &quot;STS primers&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Ace::Graphics::Panel&gt; and L&lt;Ace::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws two arrows oriented towards each other and connected by a line of a contrasting color. The length of the arrows is immaterial, but the length of the glyph itself corresponds to the length of the scaled feature.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description               Default
  ------      -----------               -------
  -connect    Whether to connect the      false
              two arrowheads by a line.
  -connect_color  The color to use for the    fgcolor
              connecting line.
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
