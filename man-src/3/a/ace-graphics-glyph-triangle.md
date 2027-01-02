---
title: "Ace::Graphics::Glyph::triangle(3)"
name: "ace-graphics-glyph-triangle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph-triangle/"
description: "Ace::Graphics::Glyph::ex – The \"triangle\" glyph"
---

<p>Ace::Graphics::Glyph::ex – The &quot;triangle&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Ace::Graphics::Panel&gt; and L&lt;Ace::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws an isoceles triangle. It is possible to draw the triangle with the base on the N, S, E, or W side.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized: <br/> Option Description Default <br/> ------ ----------- -------</p>

<pre>  -point      Whether to draw a triangle   feature width
              with base the scaled width
              of the feature or length
              point.
  -orient     On which side shall the      S
              base be? (NSEW)
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Allen Day &lt;day@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
