---
title: "Bio::Graphics::Glyph::merged_alignment(3)"
name: "bio-graphics-glyph-merged_alignment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-merged_alignment/"
description: "Bio::Graphics::Glyph::merged_alignment – The \"merged_alignment\" glyph"
---

<p>Bio::Graphics::Glyph::merged_alignment – The &quot;merged_alignment&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph acts like graded_segments but the bgcolor of segments (sub-feature) is controlled by binned scores. It also supports semantic zooming to optimize glyph drawing for larger sequence displays.</p> <h3>OPTIONS</h3>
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
<p>In addition, the merged-alignment glyph recognizes the following glyph-specific options:</p>

<pre>  Option      Description                  Default
  ------      -----------                  -------
  -max_score  Maximum value of the         Calculated
              feature's &quot;score&quot; attribute
  -min_score  Minimum value of the         Calculated
              feature's &quot;score&quot; attribute
  -bincolors  Colors assigned to bins      lightgrey powderblue cornflowerblue blue
              (in order)
  -bins       Bins to which scores are     Calculated
              assigned
  -merge_parts                             0 (false)
              Whether to simplify the 
              alignment at low magnification
  -max_gap    Do not merge across gaps     Calculated
              that exceed this threshold
</pre>
<p>If max_score and min_score are not specified, then the glyph will calculate the local maximum and minimum scores at run time.</p>
<p>If the bins are not specified, they will be calculated based on the number of colors assigned and the local (or user-specified) minimum and maximum scores. Calculated bins are equal in size.</p>
<p>User-specified bins are expressed as ranges,</p>

<pre>  bins  = 0-50 50-70 70-90 90-100
</pre>
<p>where each range means greater than the lower number and less than or equal to the higher number.</p> <h3>Simplifying the display of alignment features for large segments</h3>
<p>The &quot;merge_parts&quot; option is used for semantic zooming. Specifically, if features are small and dense, they will not be displayed very well for large segments and the color-coding will be lost. If merge-parts is set to a true value, adjacent alignment parts will be merged until a gap exceeding a calculated or user-specified value is encountered. Unless specified, the maximum gap allowed for merging adjacent features is calculated as (L/10000)*(L/500), where L = the length of the sequence displayed in the browser. The exponentially increasing gap threshold allows more aggressive merging of alignment features as the size of the displayed sequence grows larger.</p>
<p>The score of the merged feature is calculated as a weighted average. For example, consider two adjacent HSPs that are each 400 bp in length and have scores of 60% and 70%. If the merge_parts option is set to a true value, the two HSPs would be merged in the display to a single 800 bp alignment block with an average score of 65%.</p>
<p>The merge_parts option is turned off by default.</p> <h3>SAMPLE CONFIGURATION</h3>
<p>Sample gbrowse configuration stanzas for an alignment feature using this glyph. The scores are assumed to be expressed as percent identity (0-100).</p>

<pre> # base configuration
 [BLASTZ]
 feature      = blastz_alignment
 glyph        = merged_alignment
 bincolors    = #A0A0A0 powderblue cornflowerblue blue
 bins         = 60-70 70-80 80-90 90-100
 category     = Sequence Similarity Tracks
 height       = 6
 bump         = 1
 label        = 1
 fgcolor      = black
 key          = BLASTZ
</pre>
<p>Semantic zooming with defined maximum gap between merged features for different zoom levels</p>

<pre> # if the displayed segment is &gt;= 20000 in length,
 # use the merge_parts option to simplify the alignment
 # display
 [BLASTZ:20000]
 feature      = blastz_alignment
 merge_parts  = 1
 max_gap      = 50 # do not merge across gaps &gt; 50 bp
 # if the displayed segment is &gt;= 50000 in length
 [BLASTZ:50000]
 feature      = blastz_alignment
 merge_parts  = 1
 max_gap      = 500 # do not merge across gaps &gt; 500 bp
</pre>
<p>--OR--</p>
<p>Semantic zooming with dynamically calculated maximum gap</p>

<pre> # if the displayed segment is &gt;= 20000 in length,
 [BLASTZ:20000]
 feature      = blastz_alignment
 merge_parts  = 1
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Sheldon McKay &lt;mckays@cshl.edu&gt;</p>
<p>Copyright (c) 2005 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
