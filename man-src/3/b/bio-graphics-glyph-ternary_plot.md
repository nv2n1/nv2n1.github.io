---
title: "Bio::Graphics::Glyph::ternary_plot(3)"
name: "bio-graphics-glyph-ternary_plot"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-ternary_plot/"
description: "Bio::Graphics::Glyph::ternary_plot – Draw ternary plot data"
---

<p>Bio::Graphics::Glyph::ternary_plot – Draw ternary plot data</p> <h2>SYNOPSIS</h2>
<pre><code> #!/usr/bin/perl
 use strict;
 use warnings;
 use Bio::Graphics;
 use Bio::Graphics::Feature;
 my $segment  = Bio::Graphics::Feature-&gt;new(-start=&gt;1,-end=&gt;700);
 my $snp1     = Bio::Graphics::Feature-&gt;new(-start     =&gt; 500,
                                           -end       =&gt; 501,
                                           -name      =&gt; 'rs000001',
                                           -attributes=&gt; {triples =&gt; [
                                                                      [0.01, 0.81, 0.18, 'red',  'CEPH'],
                                                                      [0.25, 0.25, 0.50, 'blue', 'JPT+CHB'],
                                                                      [0.81, 0.01, 0.18, 'green','YRI'],
                                                                     ]
                                                          }
                                          );
 my $snp2     = Bio::Graphics::Feature-&gt;new(-start     =&gt; 300,
                                           -end       =&gt; 301,
                                           -name      =&gt; 'rs12345',
                                           -attributes=&gt; {triples =&gt; [
                                                                      [0.04, 0.64, 0.32, 'red',  'Controls'],
                                                                      [0.16, 0.36, 0.48, 'blue', 'Cases'],
                                                                     ]
                                                          }
                                          );
 my $panel = Bio::Graphics::Panel-&gt;new(-segment=&gt;$segment,-width=&gt;800);
 $panel-&gt;add_track($segment,-glyph=&gt;'arrow',-double=&gt;1,-tick=&gt;2);
 $panel-&gt;add_track([$snp1,$snp2],
                  -glyph    =&gt; 'ternary_plot',
                  -height   =&gt; 80,
                  -fgcolor  =&gt; 'lightgrey',
                  -vertices =&gt; ['AA','GG','AG'],
                  -label    =&gt; 1,
                 );
 print $panel-&gt;png;</code></pre><h2>DESCRIPTION</h2>
<p>This glyph draws a light gray equilateral triangle with its base centered on the feature. The top of the equilateral triangle is equal to the specified height. To look good, please choose a height of &gt;= 15.</p>
<p>Inside, the glyph will plot one or more data points using ternary plot conventions (see http://en.wikipedia.org/wiki/Ternary_plot). The data consists of a series of (A,B,C) triplets chosen such that the range of each component is [0.0,1.0] and A + B + C = 1.0. The left, right and apex of the triangle represent the proportions of A, B and C respectively. As a component approaches 1.0, it gets closer to its corresponding vertex.</p>
<p>The data can be represented as one or more feature tags called &quot;triples&quot; each in the format:</p>

<pre>   A1,B1,C1,&lt;color&gt;,&lt;label&gt;   # (color and label are optional)
</pre>
<p>or as a callback specified by the option <b>-triples</b>, which should return a list of arrays, where each array is a triple, followed by an optional color. E.G.</p>

<pre> sub my_calback {
   my $feature = shift;
   return [[0.1,0.5,0.4,'red','pt1'],[0.2,0.2,0.6,'blue','pt2'],[0.8,0.2,0.0,'green','pt4']];
 }
</pre>
<p>The color, if it is missing, will be the same as the bgcolor.</p> <h3>OPTIONS</h3>
<p>In addition to the common options, the following glyph-specific options are recognized:</p>

<pre>  Option      Description 
  ------      -----------
  -triples    The callback to return triple data.
  -vertices   Labels for the left,right &amp; top vertices
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::Graphics::Glyph::whiskerplot, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
