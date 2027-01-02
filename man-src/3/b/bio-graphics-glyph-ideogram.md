---
title: "Bio::Graphics::Glyph::ideogram(3)"
name: "bio-graphics-glyph-ideogram"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-ideogram/"
description: "Bio::Graphics::Glyph::ideogram – The \"ideogram\" glyph"
---

<p>Bio::Graphics::Glyph::ideogram – The &quot;ideogram&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws a section of a chromosome ideogram. It relies on certain data from the feature to determine which color should be used (stain) and whether the segment is a telomere or centromere or a regular cytoband. The centromeres and 'var'-marked bands are rendered with diagonal black-on-white patterns if the &quot;-patterns&quot; option is true, otherwise they are rendered in dark gray. This is to prevent a libgd2 crash on certain 64-bit platforms when rendering patterned images.</p>
<p>The cytobandband features would typically be formatted like this in GFF3:</p>

<pre> ...
 ChrX    UCSC    cytoband        136700001       139000000       .       .       .       Parent=ChrX;Name=Xq27.1;Alias=ChrXq27.1;stain=gpos75;
 ChrX    UCSC    cytoband        139000001       140700000       .       .       .       Parent=ChrX;Name=Xq27.2;Alias=ChrXq27.2;stain=gneg;
 ChrX    UCSC    cytoband        140700001       145800000       .       .       .       Parent=ChrX;Name=Xq27.3;Alias=ChrXq27.3;stain=gpos100;
 ChrX    UCSC    cytoband        145800001       153692391       .       .       .       Parent=ChrX;Name=Xq28;Alias=ChrXq28;stain=gneg;
 ChrY    UCSC    cytoband        1       1300000 .       .       .       Parent=ChrY;Name=Yp11.32;Alias=ChrYp11.32;stain=gneg;
 which in this case is a GFF-ized cytoband coordinate file from UCSC:
 http://hgdownload.cse.ucsc.edu/goldenPath/hg16/database/cytoBand.txt.gz
 and the corresponding GBrowse config options would be like this to 
 create an ideogram overview track for the whole chromosome:
 The 'chromosome' feature below would aggregated from bands and centromere using the default 
 chromosome aggregator
 [CYT:overview]
 feature       = chromosome
 glyph         = ideogram
 fgcolor       = black
 bgcolor       = gneg:white gpos25:silver gpos50:gray 
                 gpos:gray  gpos75:darkgray gpos100:black acen:cen gvar:var
 arcradius     = 6
 height        = 25
 bump          = 0
 label         = 0
 A script to reformat UCSC annotations to  GFF3 format can be found at
 the end of this documentation.
</pre> <h3>OPTIONS</h3>
<p>The following options are standard among all Glyphs. See Bio::Graphics::Glyph for a full explanation.</p>

<pre>  Option      Description                      Default
  ------      -----------                      -------
  -fgcolor      Foreground color               black
  -outlinecolor Synonym for -fgcolor
  -linewidth    Line width                     1
  -height       Height of glyph                10
  -font         Glyph font                     gdSmallFont
  -connector    Connector type                 0 (false)
  -connector_color
                Connector color                black
  -label        Whether to draw a label        0 (false)
  -description  Whether to draw a description  0 (false)
</pre>
<p>The following options are specific to the ideogram glyph.</p>

<pre>  Option      Description                      Default
  ------      -----------                      -------
  -bgcolor    Band coloring string             none
  
  -bgfallback Coloring to use when no bands    yellow
                 are present
</pre>
<p><b>-bgcolor</b> is used to map each chromosome band's &quot;stain&quot; attribute into a color or pattern. It is a string that looks like this:</p>

<pre>  gneg:white gpos25:silver gpos50:gray \
  gpos:gray  gpos75:darkgray gpos100:black acen:cen gvar:var
</pre>
<p>This is saying to use &quot;white&quot; for features whose stain attribute is &quot;gneg&quot;, &quot;silver&quot; for those whose stain attribute is &quot;gpos25&quot;, and so on. Several special values are recognized: &quot;<b>stalk</b>&quot; draws a narrower gray region and is usually used to indicate an acrocentric stalk. &quot;<b>var</b>&quot; creates a diagonal black-on-white pattern. &quot;<b>cen</b>&quot; draws a centromere.</p>
<p>If -bgcolor is just a color name, like &quot;yellow&quot;, the glyph will ignore all bands and just draw a filled in chromosome.</p>
<p>If -bgfallback is set to a color name or value, then the glyph will fall back to the indicated background color if the chromosome contains no bands.</p> <h2>UCSC TO GFF CONVERSION SCRIPT</h2>
<p>The following short script can be used to convert a UCSC cytoband annotation file into GFF format. If you have the lynx web-browser installed you can call it like this in order to download and convert the data in a single operation:</p>

<pre>  fetchideogram.pl http://hgdownload.cse.ucsc.edu/goldenPath/hg18/database/cytoBand.txt.gz
</pre>
<p>Otherwise you will need to download the file first. Note the difference between this script and input data from previous versions of ideogram.pm: UCSC annotations are used in place of NCBI annotations.</p>
<p>#!/usr/bin/perl</p>
<p>use strict; my %stains; my %centros; my %chrom_ends;</p>
<p>foreach (@ARGV) { <br/> if (/^(ftp|http|https):/) { 	$_ = &quot;lynx --dump $_ |gunzip -c|&quot;; <br/> } elsif (/\.gz$/) { 	$_ = &quot;gunzip -c $_ |&quot;; <br/> } <br/> print STDERR &quot;Processing $_\n&quot;; }</p>
<p>print &quot;##gff-version 3\n&quot;; while(&lt;&gt;) { <br/> chomp; <br/> my($chr,$start,$stop,$band,$stain) = split /\t/; <br/> $start++; <br/> $chr = ucfirst($chr); <br/> if(!(exists($chrom_ends{$chr})) || $chrom_ends{$chr} &lt; $stop) <br/> { 	$chrom_ends{$chr} = $stop; <br/> } <br/> my ($arm) = $band =~ /(p|q)\d+/; <br/> $stains{$stain} = 1; <br/> if ($stain eq 'acen') <br/> { 	$centros{$chr}-&gt;{$arm}-&gt;{start} = $stop; $centros{$chr}-&gt;{$arm}-&gt;{stop} = $start; 	next; <br/> } <br/> $chr =~ s/chr//i; <br/> print qq/$chr\tUCSC\tcytoband\t$start\t$stop\t.\t.\t.\tParent=$chr;Name=$chr;Alias=$chr$band;stain=$stain;\n/; }</p>
<p>foreach my $chr(sort keys %chrom_ends) { <br/> my $chr_orig = $chr; <br/> $chr =~ s/chr//i; <br/> print qq/$chr\tUCSC\tcentromere\t$centros{$chr_orig}-&gt;{p}-&gt;{stop}\t$centros{$chr_orig}-&gt;{q}-&gt;{start}\t.\t+\t.\tParent=$chr;Name=$chr\_cent\n/; }</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Gudmundur A. Thorisson &lt;mummi@cshl.edu&gt;</p>
<p>Copyright (c) 2001-2006 Cold Spring Harbor Laboratory</p> <h2>CONTRIBUTORS</h2>
<p>Sheldon McKay &lt;mckays@cshl.edu&lt;gt&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
