---
title: "Bio::Graphics::Glyph::xyplot(3)"
name: "bio-graphics-glyph-xyplot"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-xyplot/"
description: "Bio::Graphics::Glyph::xyplot – The xyplot glyph"
---

<p>Bio::Graphics::Glyph::xyplot – The xyplot glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph is used for drawing features that have a position on the genome and a numeric value. It can be used to represent gene prediction scores, motif-calling scores, percent similarity, microarray intensities, or other features that require a line plot.</p>
<p>The X axis represents the position on the genome, as per all other glyphs. The Y axis represents the score. Options allow you to set the height of the glyph, the maximum and minimum scores, the color of the line and axis, and the symbol to draw.</p>
<p>The plot is designed to work on a single feature group that contains subfeatures. It is the subfeatures that carry the score information. The best way to arrange for this is to create an aggregator for the feature. We'll take as an example a histogram of repeat density in which interval are spaced every megabase and the score indicates the number of repeats in the interval; we'll assume that the database has been loaded in in such a way that each interval is a distinct feature with the method name &quot;density&quot; and the source name &quot;repeat&quot;. Furthermore, all the repeat features are grouped together into a single group (the name of the group is irrelevant). If you are using Bio::DB::GFF and Bio::Graphics directly, the sequence of events would look like this:</p>

<pre>  my $agg = Bio::DB::GFF::Aggregator-&gt;new(-method    =&gt; 'repeat_density',
                                          -sub_parts =&gt; 'density:repeat');
  my $db  = Bio::DB::GFF-&gt;new(-dsn=&gt;'my_database',
                              -aggregators =&gt; $agg);
  my $segment  = $db-&gt;segment('Chr1');
  my @features = $segment-&gt;features('repeat_density');
  my $panel = Bio::Graphics::Panel-&gt;new(-pad_left=&gt;40,-pad_right=&gt;40);
  $panel-&gt;add_track(\@features,
                    -glyph =&gt; 'xyplot',
                    -graph_type=&gt;'points',
                    -point_symbol=&gt;'disc',
                    -point_radius=&gt;4,
                    -scale=&gt;'both',
                    -height=&gt;200,
  );
</pre>
<p>If you are using Generic Genome Browser, you will add this to the configuration file:</p>

<pre>  aggregators = repeat_density{density:repeat}
                clone alignment etc
</pre>
<p>Note that it is a good idea to add some padding to the left and right of the panel; otherwise the scale will be partially cut off by the edge of the image.</p>
<p>The &quot;boxes&quot; variant allows you to specify a pivot point such that scores above the pivot point are drawn in one color, and scores below are drawn in a different color. These &quot;bicolor&quot; plots are controlled by the options -bicolor_pivot, -pos_color and -neg_color, as described below.</p> <h3>OPTIONS</h3>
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
  -label        Whether to draw a label        0 (false)
  -description  Whether to draw a description  0 (false)
  -hilite       Highlight color                undef (no color)
</pre>
<p>In addition, the xyplot glyph recognizes the following glyph-specific options:</p>

<pre>  Option         Description                  Default
  ------         -----------                  -------
  -max_score   Maximum value of the           Calculated
               feature's &quot;score&quot; attribute
  -min_score   Minimum value of the           Calculated
               feature's &quot;score&quot; attributes
  -graph_type  Type of graph to generate.     Histogram
               Options are: &quot;histogram&quot;,
               &quot;boxes&quot;, &quot;line&quot;, &quot;points&quot;,
               or &quot;linepoints&quot;.
  -point_symbol Symbol to use. Options are    none
                &quot;triangle&quot;, &quot;square&quot;, &quot;disc&quot;,
                &quot;filled_triangle&quot;,
                &quot;filled_square&quot;,
                &quot;filled_disc&quot;,&quot;point&quot;,
                and &quot;none&quot;.
  -point_radius Radius of the symbol, in      4
                pixels (does not apply
                to &quot;point&quot;)
  -scale        Position where the Y axis     none
                scale is drawn if any.
                It should be one of
                &quot;left&quot;, &quot;right&quot;, &quot;both&quot; or &quot;none&quot;
  -graph_height Specify height of the graph   Same as the
                                              &quot;height&quot; option.
  -part_color  For boxes &amp; points only,       none
               bgcolor of each part (should
               be a callback). Supersedes
               -neg_color.
  -scale_color Color of the scale             Same as fgcolor
  -clip        If min_score and/or max_score  false
               are manually specified, then
               setting this to true will
               cause values outside the
               range to be clipped.
  -bicolor_pivot                              0
               Where to pivot the two colors
               when drawing bicolor plots.
               Scores greater than this value will
               be drawn using -pos_color.
               Scores lower than this value will
               be drawn using -neg_color.
  -pos_color   When drawing bicolor plots,    same as bgcolor
               the fill color to use for
               values that are above 
               the pivot point.
  -neg_color   When drawing bicolor plots,    same as bgcolor
               the fill color to use for values
               that are below the pivot point.
</pre>
<p>Note that when drawing scales on the left or right that the scale is actually drawn a few pixels <b>outside</b> the boundaries of the glyph. You may wish to add some padding to the image using -pad_left and -pad_right when you create the panel.</p>
<p>The <b>-part_color</b> option can be used to color each part of the graph. Only the &quot;boxes&quot;, &quot;points&quot; and &quot;linepoints&quot; styles are affected by this. Here's a simple example:</p>

<pre>  $panel-&gt;add_track-&gt;(\@affymetrix_data,
                      -glyph      =&gt; 'xyplot',
                      -graph_type =&gt; 'boxes',
                      -part_color =&gt; sub {
                                   my $score = shift-&gt;score;
                                   return 'red' if $score &lt; 0;
                                   return 'lightblue' if $score &lt; 500;
                                   return 'blue'      if $score &gt;= 500;
                                  }
                      );
</pre> <h3>METHODS</h3>
<p>For those developers wishing to derive new modules based on this glyph, the main method to override is:</p>
<dl> 
<dt>'method_name' = $glyph-&gt;lookup_draw_method($type)</dt> 
<dd>This method accepts the name of a graph type (such as 'histogram') and returns the name of a method that will be called to draw the contents of the graph, for example '_draw_histogram'. This method will be called with three arguments:  <pre>   $self-&gt;$draw_method($gd,$left,$top,$y_origin)
    </pre> <p>where $gd is the GD object, $left and $top are the left and right positions of the whole glyph (which includes the scale and label), and $y_origin is the position of the zero value on the y axis (in pixels). By the time this method is called, the y axis and labels will already have been drawn, and the scale of the drawing (in pixels per unit score) will have been calculated and stored in $self-&gt;{_scale}. The y position (in pixels) of each point to graph will have been stored into the part, as $part-&gt;{_y_position}. Hence you could draw a simple scatter plot with this code:</p>  <pre> sub lookup_draw_method {
    my $self = shift;
    my $type = shift;
    if ($type eq 'simple_scatterplot') {
      return 'draw_points';
    } else {
      return $self-&gt;SUPER::lookup_draw_method($type);
    }
 }
 sub draw_points {
  my $self = shift;
  my ($gd,$left,$top) = @_;
  my @parts   = $self-&gt;parts;
  my $bgcolor = $self-&gt;bgcolor;
  for my $part (@parts) {
    my ($x1,$y1,$x2,$y2) = $part-&gt;calculate_boundaries($left,$top);
    my $x = ($x1+$x2)/2;  # take center
    my $y = $part-&gt;{_y_position};
    $gd-&gt;setPixel($x,$y,$bgcolor);
 }
    </pre> <p><b>lookup_draw_method()</b> may return multiple method names if needed. Each will be called in turn.</p> </dd> 
<dt>$y_position = $self-&gt;score2position($score)</dt> 
<dd>Translate a score into a y pixel position, obeying clipping rules and min and max values.</dd>
</dl> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Track, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::anchored_arrow, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::box, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
