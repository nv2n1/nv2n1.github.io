---
title: "Bio::Graphics::Glyph::allele_tower(3)"
name: "bio-graphics-glyph-allele_tower"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-allele_tower/"
description: "Bio::Graphics::Glyph::allele_tower – The \"allele_tower\" glyph"
---

<p>Bio::Graphics::Glyph::allele_tower – The &quot;allele_tower&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See &lt;Bio::Graphics::Panel&gt; and &lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws a letter for each allele found at a SNP position, one above the other (i.e. in a column). For example: <br/> A <br/> G</p>
<p>See also http://www.hapmap.org/cgi-perl/gbrowse/gbrowse 'genotyped SNPs' for an example.</p>
<p>The common options are available (except height which is calculated based on the number of alleles). In addition, if you give the glyph the minor allele frequency (MAF) and indicate which is the minor allele, the glyph will display these differences.</p> <h3>GETTING THE ALLELES</h3>
<p>To specify the alleles, create an &quot;Alleles&quot; attribute for the feature. There should be two such attributes. For example, for a T/G polymorphism, the GFF load file should look like:</p>

<pre> Chr3  .  SNP   12345 12345 . . . SNP ABC123; Alleles T ; Alleles G
</pre>
<p>Alternatively, you can pass an &quot;alleles&quot; callback to the appropriate section of the config file. This option should return the two alleles separated by a slash:</p>

<pre>  alleles = sub {
        my $snp = shift;
        my @d   = $snp-&gt;get_tag_values('AllelePair');
        return join &quot;/&quot;,@d;
    }
</pre> <h3>OPTIONS</h3>
<pre> . Glyph Colour
 . Different colour for alleles on the reverse strand
 . Print out the complement for alleles on the reverse strand
 . Major allele shown in bold
 . Horizontal histogram to show allele frequency
</pre>
<p><i>GLYPH COLOR</i></p>
<p>The glyph color can be configured to be different if the feature is on the plus or minus strand. Use fgcolor to define the glyph color for the plus strand and bgcolor for the minus strand. For example:</p>

<pre>   fgcolor     = blue
   bgcolor     = red
</pre>
<p>For this option to work, you must also set ref_strand to return the strand of the feature: <br/> ref_strand = sub {shift-&gt;strand}</p>
<p><i>REVERSE STRAND ALLELES</i></p>
<p>If the alleles on the negative strand need to be the complement of what is listed in the GFF files, (e.g. A/G becomes T/C), set the complement option to have value 1</p>
<p>complement = 1</p>
<p>For this option to work, you must also set ref_strand to return the strand of the feature:</p>
<p>ref_strand = sub {shift-&gt;strand}</p>
<p><i>MAJOR/MINOR ALLELE</i></p>
<p>Use the 'minor_allele' option to return the minor allele for the SNP. If you use this option, the major allele will appear in bold type.</p>
<p><i>ALLELE FREQUENCY HISTOGRAMS</i></p>
<p>Use the 'maf' option to return the minor allele frequency for the SNP. If you use this option, a horizontal histogram will be drawn next to the alleles, to indicate their relative frequencies. e.g.</p>

<pre> A______
 C__
</pre>
<p>Note: The 'label' option must be set to 1 (i.e. on) and the 'minor_allele' option must return a valid allele for this to work.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::allele_tower, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Fiona Cunningham &lt;cunningh@cshl.edu&gt; in Lincoln Stein's lab &lt;steinl@cshl.edu&gt;.</p>
<p>Copyright (c) 2003 Cold Spring Harbor Laboratory</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
