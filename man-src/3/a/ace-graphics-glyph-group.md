---
title: "Ace::Graphics::Glyph::group(3)"
name: "ace-graphics-glyph-group"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph-group/"
description: "Ace::Graphics::Glyph::group – The group glyph"
---

<p>Ace::Graphics::Glyph::group – The group glyph</p> <h2>SYNOPSIS</h2>
<pre><code>none</code></pre><h2>DESCRIPTION</h2>
<p>This is an internal glyph type, used by Ace::Graphics::Track for moving sets of glyphs around as a group. This glyph is created automatically when processing a set of features passed to Ace::Graphics::Panel-&gt;new as an array ref.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description               Default
  ------      -----------               -------
  -connect    Whether to connect members  false
              of the group by a dashed
              line.
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
