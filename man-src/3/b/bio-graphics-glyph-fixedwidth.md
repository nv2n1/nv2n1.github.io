---
title: "Bio::Graphics::Glyph::fixedwidth(3)"
name: "bio-graphics-glyph-fixedwidth"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-fixedwidth/"
description: "Bio::Graphics::Glyph::fixedwidth – A base class fixed width glyphs"
---

<p>Bio::Graphics::Glyph::fixedwidth – A base class fixed width glyphs</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Graphics;
 use Bio::Seq;
 use Bio::SeqFeature::Generic;
 my $bsg = 'Bio::SeqFeature::Generic';
 my $seq    = Bio::Seq-&gt;new(-length=&gt;1000);
 my $whole  = $bsg-&gt;new(-display_name =&gt; 'Clone82',
                        -start        =&gt; 1,
                        -end          =&gt; $seq-&gt;length);
 my $f1     = $bsg-&gt;new(-start        =&gt; 100,
                        -end          =&gt; 300,
                        -display_name =&gt; 'feature 1',
                       );
 my $f2      = $bsg-&gt;new(-start        =&gt; 500,
                         -end          =&gt; 800,
                         -display_name =&gt; 'feature 2',
                       );
 my $panel = Bio::Graphics::Panel-&gt;new(-length    =&gt; $seq-&gt;length,
                                       -width     =&gt; 800,
                                       -key_style =&gt; 'between',
                                       -pad_left  =&gt; 10,
                                       -pad_right =&gt; 10,
                                      );
 $panel-&gt;add_track($whole,
                   -glyph    =&gt; 'arrow',
                   -double   =&gt; 1,
                   -tick     =&gt; 2,
                   -label    =&gt; 1,
                   );
 $panel-&gt;add_track([$f1,$f2],
                   -glyph    =&gt; 'fixedwidth',
                   -label    =&gt; 1,
                   -fixed_height =&gt; 20,
                   -fixed_width  =&gt; 20,
                   -key       =&gt; 'fixed width');
 binmode STDOUT;
 print $panel-&gt;png;</code></pre><h2>DESCRIPTION</h2>
<p>This glyph is a base class for glyphs that wish to draw a fixed width content, such as an icon, image, scatterplot, and it would be inappropriate for the content to be stretched to match the start and end point of the associated feature. Instead the glyph draws a simple box spanning the feature's start:end region, two diagonal connecting lines, and then a fixed width rectangle beneath the box.</p>
<p>This glyph does nothing very interesting itself. It is intended that subclasses should override the <b>draw_contents()</b> method to draw something interesting. See &quot;Subclassing&quot; for a simple example.</p> <h3>OPTIONS</h3>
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
<p>The following additional options are available to the &quot;fixedwidth&quot; glyph:</p>

<pre>  Option            Description                       Default
  ------            -----------                       -------
  -fixed_width      Width of the content                 0
  -fixed_height     Height of the content                Same as -height
  -fixed_gap        Vertical gap between the box         8
                    that shows the extent of the
                    feature and the fixed-width
                    content.
                    If -fixed_gap is less than 8
                    then the diagonal connecting
                    lines are not drawn.
</pre> <h3>EXAMPLE SUBCLASS</h3>
<p>To draw something interesting in the fixed rectangle, override the draw_contents method. It takes four arguments consisting of the GD object, and the left, top, right and bottom coordinates of the fixed rectangle. Example:</p>

<pre> package Bio::Graphics::Glyph::fixedexample;
 use strict;
 use base 'Bio::Graphics::Glyph::fixedwidth';
 sub draw_contents {
   my $self = shift;
   my ($gd,$left,$top,$right,$bottom) = @_;
   $self-&gt;unfilled_box($gd,$left,$top,$right,$bottom);
   $gd-&gt;line($left,$top,$right,$bottom,$self-&gt;fgcolor);
   $gd-&gt;line($left,$bottom,$right,$top,$self-&gt;fgcolor);
 }
 1;
</pre>
<p>This will draw the outline of the fixed rectangle. The rectangle will contain two diagonal lines. Not very interesting, but an example, nonetheless.</p>
<p>See the stackedplot glyph for a more interesting subclass.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>This glyph should used as the base for the image glyph, but isn't. This will be fixed.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;</p>
<p>Copyright (c) 2007 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
