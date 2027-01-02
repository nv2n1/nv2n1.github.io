---
title: "Bio::Graphics::Glyph::processed_transcript(3)"
name: "bio-graphics-glyph-processed_transcript"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-processed_transcript/"
description: "Bio::Graphics::Glyph::processed_transcript – The sequence ontology transcript glyph"
---

<p>Bio::Graphics::Glyph::processed_transcript – The sequence ontology transcript glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph is used for drawing processed transcripts that have both CDS and UTR segments. The CDS is drawn in the background color, and the UTRs are drawn in an alternate color selected by the utr_color option. In addition, you can make the UTRs thinner than the CDS by setting the &quot;thin_utr&quot; option.</p>
<p>For this glyph to produce the desired results, you should pass it a compound Bio::SeqFeature that has subfeatures of primary_tag &quot;CDS&quot; and &quot;UTR&quot;. In fact, you may give it more specific types of UTR, including 5'-UTR, 3'-UTR, or the Sequence Ontology terms &quot;untranslated_region,&quot; &quot;five_prime_untranslated_region,&quot; and &quot;three_prime_untranslated_region.&quot;</p> <h3>OPTIONS</h3>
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
  -connector    Connector type                 undef (false)
  -connector_color
                Connector color                black
  -label        Whether to draw a label        undef (false)
  -description  Whether to draw a description  undef (false)
  -strand_arrow Whether to indicate            undef (false)
                 strandedness
  -hilite       Highlight color                undef (no color)
</pre>
<p>In addition, the alignment glyph recognizes the following glyph-specific options:</p>

<pre>  Option         Description                  Default
  ------         -----------                  -------
  -thin_utr      Flag.  If true, UTRs will      undef (false)
                 be drawn at 2/3 of the
                 height of CDS segments.
  -utr_color     Color of UTR segments.         Gray #D0D0D0
  -decorate_introns
                 Draw strand with little arrows undef (false)
                 on the intron.
  -adjust_exons  Fix exons so that they don't   undef (false)
                 overlap UTRs
  -implied_utrs  Whether UTRs should be implied undef (false)
                 from exons and CDS features
  -one_cds       Some databases (e.g. FlyBase) represent their
                 transcripts as having a single CDS that is
                 broken up into multiple parts. Set this to
                 true to display this type of feature.
</pre>
<p>The <b>-adjust_exons</b> option is needed to handle features in which the exons (SO type &quot;exon&quot;) overlaps with the UTRs (SO types &quot;five_prime_UTR&quot; and &quot;three_prime_UTR&quot;). The exon parts of the glyph will be clipped so that it doesn't overlap with the UTR parts.</p>
<p>The <b>-implied_utrs</b> option is needed if there are no explicit UTR features. In this case, UTRs are derived by subtracting the positions of &quot;CDS&quot; subfeatures from the positions of &quot;exon&quot; subfeatures. <b>-implied_utrs</b> implies the <b>-adjust_exons</b> option.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
