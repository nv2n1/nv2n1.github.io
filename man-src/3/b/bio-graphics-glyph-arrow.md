---
title: "Bio::Graphics::Glyph::arrow(3)"
name: "bio-graphics-glyph-arrow"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-arrow/"
description: "Bio::Graphics::Glyph::arrow – the \"arrow\" glyph"
---

<p>Bio::Graphics::Glyph::arrow – the &quot;arrow&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws arrows. Depending on options, the arrows can be labeled, be oriented vertically or horizontally, or can contain major and minor ticks suitable for use as a scale.</p> <h3>OPTIONS</h3>
<p>The following options are standard among all Glyphs. See Bio::Graphics::Glyph for a full explanation.</p>

<pre>  Option      Description                      Default
  ------      -----------                      -------
  -fgcolor      Foreground color               black
  -outlinecolor Synonym for -fgcolor
  -bgcolor      Background color               turquoise
  -fillcolor    Synonym for -bgcolor
  -linewidth    Line width                     1
  -height       Height of glyph                10
  -font         Glyph font                     gdSmallFont
  -connector    Connector type                 0 (false)
  -connector_color
                Connector color                black
  -label        Whether to draw a label        0 (false)
  -description  Whether to draw a description  0 (false)
  -hilite       Highlight color                undef (no color)
</pre>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description               Default
  ------      -----------               -------
  -tick       Whether to draw major             0
              and minor ticks.
              0 = no ticks
              1 = major ticks
              2 = minor ticks
  -tickcolor  Color to use for tick marks       fgcolor
  -tickwidth  Line width to use for ticks       linewidth
  -parallel   Whether to draw the arrow         1 (true)
              parallel to the sequence
              or perpendicular to it.
  -northeast  Force a north or east             1 (true)
              arrowhead(depending 
              on orientation)
  -east       synonym of above
  -southwest  Force a south or west             1 (true)
              arrowhead(depending 
              on orientation)
  -west       synonym of above
  -double     force-doubleheaded arrow          0 (false)
  -base       Draw a vertical base at the       0 (false)
              non-arrowhead side
  -scale      Reset the labels on the arrow     0 (false)
              to reflect an externally 
              established scale.
  -arrowstyle &quot;regular&quot; to create a simple      regular
              arrowhead.  &quot;filled&quot; to create
              a thick filled arrowhead
  -relative_coords 
                 use relative coordinates       0 (false)
                 for scale
  -relative_coords_offset 
                 set the relative offset        1 
                 for scale
  -label_intervals                              0 (false)
              Put the numeric labels on the
              intervals between the ticks 
              rather than on the ticks
              themselves.
  -units      add units to the tick labels      none
              e.g. bp
  -unit_divider                                 1
              divide tick labels by the
              indicated amount prior to
              displaying (use, for example
              if you want to display in
              cR units)
</pre>
<p>Set -parallel to 0 (false) to display a point-like feature such as a polymorphism, or to indicate an important location. If the feature start == end, then the glyph will draw a single arrow at the designated location:</p>

<pre>       ^
       |
</pre>
<p>Otherwise, there will be two arrows at the start and end:</p>

<pre>       ^              ^
       |              |
</pre>
<p>Scale: Pass in a externally established scale to reset the labels on the arrow. This is particularly useful for manually constructed images where the founding parameters of the panel are not 1-based. For example, a genetic map interval ranging from 0.1 - 0.3 can be constructed by first multiplying every value by 100. Passing</p>

<pre>  arrow(-scale=&gt;100);
</pre>
<p>will draw tick marks labelled appropriately to your external scale.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
