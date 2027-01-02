---
title: "Bio::Graphics::Glyph::dna(3)"
name: "bio-graphics-glyph-dna"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-dna/"
description: "Bio::Graphics::Glyph::dna – The \"dna\" glyph"
---

<p>Bio::Graphics::Glyph::dna – The &quot;dna&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws DNA sequences. At high magnifications, this glyph will draw the actual base pairs of the sequence (both strands). At low magnifications, the glyph will plot the GC content. By default, the GC calculation will use non-overlapping bins, but this can be changed by specifying the gc_window option, in which case, a sliding window calculation will be used.</p>
<p>For this glyph to work, the feature must return a Bio::PrimarySeq DNA object in response to the <b>seq()</b> method. For example, you can use a Bio::SeqFeature::Generic object with an attached Bio::PrimarySeq like this:</p>

<pre>  my $dna = Bio::PrimarySeq-&gt;new( -seq =&gt; 'A' x 1000 );
  my $feature = Bio::SeqFeature::Generic-&gt;new( -start =&gt; 1, -end =&gt; 800 );
  $feature-&gt;attach_seq($dna);
  $panel-&gt;add_track( $feature, -glyph =&gt; 'dna' );
</pre>
<p>A Bio::Graphics::Feature object may also be used.</p> <h3>OPTIONS</h3>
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
  -do_gc      Whether to draw the GC      true
              graph at low mags
  -gc_window  Size of the sliding window  E&lt;lt&gt;noneE&lt;gt&gt;
              to use in the GC content 
              calculation.  If this is 
              not defined, non-
              overlapping bins will be 
              used. If this is set to
              &quot;auto&quot;, then the glyph will
              choose a window equal to
              1% of the interval.
  -gc_bins    Fixed number of intervals   100
              to sample across the
              panel.
  -axis_color Color of the vertical axes  fgcolor
              in the GC content graph
  -strand      Show both forward and      auto
              reverse strand, one of
              &quot;forward&quot;, &quot;reverse&quot;,
              &quot;both&quot; or &quot;auto&quot;.
              In &quot;auto&quot; mode,
              +1 strand features will
              show the plus strand
              -1 strand features will
              show the reverse complement
              and strandless features will
              show both
</pre>
<p>NOTE: -gc_window=&gt;'auto' gives nice results and is recommended for drawing GC content. The GC content axes draw slightly outside the panel, so you may wish to add some extra padding on the right and left.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Sliding window GC calculation added by Peter Ashton &lt;pda@sanger.ac.uk&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
