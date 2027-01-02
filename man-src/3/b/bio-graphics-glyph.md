---
title: "Bio::Graphics::Glyph(3)"
name: "bio-graphics-glyph"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph/"
description: "Bio::Graphics::Glyph – Base class for Bio::Graphics::Glyph objects"
---

<p>Bio::Graphics::Glyph – Base class for Bio::Graphics::Glyph objects</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::Graphics::Panel.</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Graphics::Glyph is the base class for all glyph objects. Each glyph is a wrapper around an Bio:SeqFeatureI object, knows how to render itself on an Bio::Graphics::Panel, and has a variety of configuration variables.</p>
<p>End developers will not ordinarily work directly with Bio::Graphics::Glyph objects, but with Bio::Graphics::Glyph::generic and its subclasses. Similarly, most glyph developers will want to subclass from Bio::Graphics::Glyph::generic because the latter provides labeling and arrow-drawing facilities.</p> <h2>METHODS</h2>
<p>This section describes the class and object methods for Bio::Graphics::Glyph.</p> <h3>CONSTRUCTORS</h3>
<p>Bio::Graphics::Glyph objects are constructed automatically by an Bio::Graphics::Glyph::Factory, and are not usually created by end-developer code.</p>
<dl> 
<dt>$glyph = Bio::Graphics::Glyph-&gt;new(-feature=&gt;$feature,-factory=&gt;$factory)</dt> 
<dd>Given a sequence feature, creates an Bio::Graphics::Glyph object to display it. The <b>-feature</b> argument points to the Bio:SeqFeatureI object to display, and <b>-factory</b> indicates an Bio::Graphics::Glyph::Factory object from which the glyph will fetch all its run-time configuration information. Factories are created and manipulated by the Bio::Graphics::Panel object. <p>A standard set of options are recognized. See OPTIONS.</p> </dd>
</dl> <h3>OBJECT METHODS</h3>
<p>Once a glyph is created, it responds to a large number of methods. In this section, these methods are grouped into related categories.</p>
<p>Retrieving glyph context:</p>
<dl> 
<dt>$factory = $glyph-&gt;factory</dt> 
<dd>Get the Bio::Graphics::Glyph::Factory associated with this object. This cannot be changed once it is set.</dd> 
<dt>$panel = $glyph-&gt;panel</dt> 
<dd>Get the Bio::Graphics::Panel associated with this object. This cannot be changed once it is set.</dd> 
<dt>$feature = $glyph-&gt;feature</dt> 
<dd>Get the sequence feature associated with this object. This cannot be changed once it is set.</dd> 
<dt>$feature = $glyph-&gt;<b>parent_feature()</b></dt> 
<dd>Within callbacks only, the <b>parent_feature()</b> method returns the parent of the current feature, if there is one. Called with a numeric argument, ascends the parentage tree: <b>parent_feature</b>(1) will return the parent, <b>parent_feature</b>(2) will return the grandparent, etc. If there is no parent, returns undef.</dd> 
<dt>$feature = $glyph-&gt;add_feature(@features)</dt> 
<dd>Add the list of features to the glyph, creating subparts. This is most common done with the track glyph returned by Bio::Graphics::Panel-&gt;<b>add_track()</b>. <p>If the Bio::Graphics::Panel was initialized with <b>-feature_limit</b> set to a non-zero value, then calls to a track glyph's <b>add_feature()</b> method will maintain a count of features added to the track. Once the feature count exceeds the value set in -feature_limit, additional features will displace existing ones in a way that effects a uniform sampling of the total feature set. This is useful to protect against excessively large tracks. The total number of features added can be retrieved by calling the glyph's <b>feature_count()</b> method.</p> </dd> 
<dt>$feature = $glyph-&gt;add_group(@features)</dt> 
<dd>This is similar to <b>add_feature()</b>, but the list of features is treated as a group and can be configured as a set.</dd> 
<dt>$glyph-&gt;finished</dt> 
<dd>When you are finished with a glyph, you can call its <b>finished()</b> method in order to break cycles that would otherwise cause memory leaks. <b>finished()</b> is typically only used by the Panel object.</dd> 
<dt>$subglyph = $glyph-&gt;make_subglyph($level,@sub_features)</dt> 
<dd>This method is called to create subglyphs from a list of subfeatures. The $level indicates the current level of the glyph (top-level glyphs are level 0, subglyphs are level 1, etc). <p>Ordinarily this method simply calls $self-&gt;factory-&gt;make_subglyph($level,@sub_features). Override it in subclasses to create subglyphs of a particular type. For example:</p>  <pre> sub make_subglyph {
    my $self = shift;
    my $level = shift;
    my $factory = $self-&gt;factory;
    $factory-&gt;make_glyph($factory,'arrow',@_);
 }
    </pre> </dd> 
<dt>$count = $glyph-&gt;<b>feature_count()</b></dt> 
<dd>Return the number of features added to this glyph via <b>add_feature()</b>.</dd> 
<dt>$flag = $glyph-&gt;<b>features_clipped()</b></dt> 
<dd>If the panel was initialized with -feature_limit set to a non-zero value, then calls to <b>add_features()</b> will limit the number of glyphs to the indicated value. If this value was exceeded, then <b>features_clipped()</b> will return true.</dd>
</dl>
<p>Retrieving glyph options:</p>
<dl> 
<dt>$fgcolor = $glyph-&gt;fgcolor</dt> 
 
<dt>$bgcolor = $glyph-&gt;bgcolor</dt> 
 
<dt>$fontcolor = $glyph-&gt;fontcolor</dt> 
 
<dt>$fontcolor = $glyph-&gt;font2color</dt> 
 
<dt>$fillcolor = $glyph-&gt;fillcolor</dt> 
<dd>These methods return the configured foreground, background, font, alternative font, and fill colors for the glyph in the form of a GD::Image color index.</dd> 
<dt>$color = $glyph-&gt;tkcolor</dt> 
<dd>This method returns a color to be used to flood-fill the entire glyph before drawing (currently used by the &quot;track&quot; glyph).</dd> 
<dt>($left,$top,$right,$bottom) = $glyph-&gt;bounds($dx,$dy)</dt> 
<dd>Given the topleft coordinates of the glyph, return the bounding box of its contents, exclusive of padding. This is typically called by the <b>draw()</b> and <b>draw_component()</b> methods to recover the position of the glyph.</dd> 
<dt>($left,$top,$right,$bottom) = $glyph-&gt;calculate_boundaries($dx,$dy)</dt> 
<dd>An alias for <b>bounds()</b>, used by some glyphs for compatibility with older versions of this module.</dd> 
<dt>$width = $glyph-&gt;width([$newwidth])</dt> 
<dd>Return the width of the glyph, not including left or right padding. This is ordinarily set internally based on the size of the feature and the scale of the panel.</dd> 
<dt>$width = $glyph-&gt;layout_width</dt> 
<dd>Returns the width of the glyph including left and right padding.</dd> 
<dt>$width = $glyph-&gt;height</dt> 
<dd>Returns the height of the glyph, not including the top or bottom padding. This is calculated from the &quot;height&quot; option and cannot be changed.</dd> 
<dt>$font = $glyph-&gt;font</dt> 
<dd>Return the font for the glyph.</dd> 
<dt>$option = $glyph-&gt;option($option)</dt> 
<dd>Return the value of the indicated option.</dd> 
<dt>$index = $glyph-&gt;color($option_name)</dt> 
<dd>Given an option name that corresponds to a color (e.g. 'fgcolor') look up the option and translate it into a GD color index.</dd> 
<dt>$index = $glyph-&gt;translate_color($color)</dt> 
<dd>Given a symbolic or #RRGGBB-form color name, returns its GD index.</dd> 
<dt>$level = $glyph-&gt;level</dt> 
<dd>The &quot;level&quot; is the nesting level of the glyph. Groups are level -1, top level glyphs are level 0, subparts (e.g. exons) are level 1 and so forth.</dd> 
<dt>@parts = $glyph-&gt;parts</dt> 
<dd>For glyphs that can contain subparts (e.g. the segments glyph), this method will return the list of subglyphs it contains. Subglyphs are created automatically by the <b>new()</b> method and are created subject to the maximum recursion depth specified by the <b>maxdepth()</b> method and/or the -maxdepth option.</dd>
</dl>
<p>Setting an option:</p>
<dl> 
<dt>$glyph-&gt;configure(-name=&gt;$value)</dt> 
<dd>You may change a glyph option after it is created using <b>set_option()</b>. This is most commonly used to configure track glyphs.</dd>
</dl>
<p>Retrieving information about the sequence:</p>
<dl> 
<dt>$start = $glyph-&gt;start</dt> 
 
<dt>$end = $glyph-&gt;end</dt> 
<dd>These methods return the start and end of the glyph in base pair units.</dd> 
<dt>$offset = $glyph-&gt;offset</dt> 
<dd>Returns the offset of the segment (the base pair at the far left of the image).</dd> 
<dt>$length = $glyph-&gt;length</dt> 
<dd>Returns the length of the sequence segment.</dd>
</dl>
<p>Retrieving formatting information:</p>
<dl> 
<dt>$top = $glyph-&gt;top</dt> 
 
<dt>$left = $glyph-&gt;left</dt> 
 
<dt>$bottom = $glyph-&gt;bottom</dt> 
 
<dt>$right = $glyph-&gt;right</dt> 
<dd>These methods return the top, left, bottom and right of the glyph in pixel coordinates.</dd> 
<dt>$height = $glyph-&gt;height</dt> 
<dd>Returns the height of the glyph. This may be somewhat larger or smaller than the height suggested by the GlyphFactory, depending on the type of the glyph.</dd> 
<dt>$scale = $glyph-&gt;scale</dt> 
<dd>Get the scale for the glyph in pixels/bp.</dd> 
<dt>$height = $glyph-&gt;labelheight</dt> 
<dd>Return the height of the label, if any.</dd> 
<dt>$label = $glyph-&gt;label</dt> 
<dd>Return a human-readable label for the glyph.</dd>
</dl>
<p>These methods are called by Bio::Graphics::Track during the layout process:</p>
<dl> 
<dt>$glyph-&gt;move($dx,$dy)</dt> 
<dd>Move the glyph in pixel coordinates by the indicated delta-x and delta-y values.</dd> 
<dt>($x1,$y1,$x2,$y2) = $glyph-&gt;box</dt> 
<dd>Return the current position of the glyph.</dd>
</dl>
<p>These methods are intended to be overridden in subclasses:</p>
<dl> 
<dt>$glyph-&gt;calculate_height</dt> 
<dd>Calculate the height of the glyph.</dd> 
<dt>$glyph-&gt;calculate_left</dt> 
<dd>Calculate the left side of the glyph.</dd> 
<dt>$glyph-&gt;calculate_right</dt> 
<dd>Calculate the right side of the glyph.</dd> 
<dt>$glyph-&gt;draw($gd,$left,$top)</dt> 
<dd>Optionally offset the glyph by the indicated amount and draw it onto the GD::Image object.</dd> 
<dt>$glyph-&gt;draw_label($gd,$left,$top)</dt> 
<dd>Draw the label for the glyph onto the provided GD::Image object, optionally offsetting by the amounts indicated in $left and $right.</dd> 
<dt>$glyph-&gt;<b>maxdepth()</b></dt> 
<dd>This returns the maximum number of levels of feature subparts that the glyph will recurse through. For example, returning 0 indicates that the glyph will only draw the top-level feature. Returning 1 indicates that it will only draw the top-level feature and one level of subfeatures. Returning 2 will descend down two levels. Overriding this method will speed up rendering by avoiding creating of a bunch of subglyphs that will never be drawn. <p>The default behavior is to return undef (unlimited levels of descent) unless the -maxdepth option is passed, in which case this number is returned.</p> <p>Note that Bio::Graphics::Glyph::generic overrides <b>maxdepth()</b> to return 0, meaning no descent into subparts will be performed.</p> </dd>
</dl>
<p>These methods are useful utility routines:</p>
<dl> 
<dt>@pixels = $glyph-&gt;map_pt(@bases);</dt> 
<dd>Map the list of base position, given in base pair units, into pixels, using the current scale and glyph position. This method will accept a single base position or an array.</dd> 
<dt>$glyph-&gt;filled_box($gd,$x1,$y1,$x2,$y2)</dt> 
<dd>Draw a filled rectangle with the appropriate foreground and fill colors, and pen width onto the GD::Image object given by $gd, using the provided rectangle coordinates.</dd> 
<dt>$glyph-&gt;filled_oval($gd,$x1,$y1,$x2,$y2)</dt> 
<dd>As above, but draws an oval inscribed on the rectangle.</dd> 
<dt>$glyph-&gt;exceeds_depth</dt> 
<dd>Returns true if descending into another level of subfeatures will exceed the value returned by <b>maxdepth()</b>.</dd>
</dl> <h3>OPTIONS</h3>
<p>The following options are standard among all Glyphs. See individual glyph pages for more options.</p>
<p>Also try out the glyph_help.pl script, which attempts to document each glyph's shared and specific options and provides an interface for graphically inspecting the effect of different options.</p>

<pre>  Option      Description                      Default
  ------      -----------                      -------
  -fgcolor      Foreground color               black
  -bgcolor      Background color               turquoise
  -fillcolor    Synonym for -bgcolor
  -linewidth    Line width                     1
  -height       Height of glyph                10
  -font         Glyph font                     gdSmallFont
  -connector    Connector type                 undef (false)
  -connector_color
                Connector color                black
  -strand_arrow Whether to indicate            undef (false)
                 strandedness
  -stranded     Whether to indicate            undef (false)
                 strandedness
                 (same as above))
  -label        Whether to draw a label        undef (false)
  -description  Whether to draw a description  undef (false)
  -no_subparts  Set to true to prevent         undef (false)
                drawing of the subparts
                of a feature.
  -ignore_sub_part Give the types/methods of   undef
                subparts to ignore (as a 
                space delimited list).
  -maxdepth     Specifies the maximum number   undef (unlimited) 
                child-generations to decend
                when getting subfeatures
  -sort_order   Specify layout sort order      &quot;default&quot;
  -always_sort  Sort even when bumping is off  undef (false)
  -bump_limit   Maximum number of levels to bump undef (unlimited)
  -hilite       Highlight color                undef (no color)
  -link, -title, -target
               These options are used when creating imagemaps
               for display on the web.  See L&lt;Bio::Graphics::Panel/&quot;Creating Imagemaps&quot;&gt;.
</pre>
<p>For glyphs that consist of multiple segments, the <b>-connector</b> option controls what's drawn between the segments. The default is undef (no connector). Options include:</p>

<pre>   &quot;hat&quot;     an upward-angling conector
   &quot;solid&quot;   a straight horizontal connector
   &quot;quill&quot;   a decorated line with small arrows indicating strandedness
             (like the UCSC Genome Browser uses)
   &quot;dashed&quot;  a horizontal dashed line.
   &quot;crossed&quot; a straight horizontal connector with an &quot;X&quot; on it
              (Can be used when segments are not yet validated
               by some internal experiments...)
</pre>
<p>The <b>-connector_color</b> option controls the color of the connector, if any.</p>
<p>The label is printed above the glyph. You may pass an anonymous subroutine to <b>-label</b>, in which case the subroutine will be invoked with the feature as its single argument and is expected to return the string to use as the label. If you provide the numeric value &quot;1&quot; to <b>-label</b>, the label will be read off the feature's <b>seqname()</b>, <b>info()</b> and <b>primary_tag()</b> methods will be called until a suitable name is found. To create a label with the text &quot;1&quot;, pass the string &quot;1 &quot;. (A 1 followed by a space).</p>
<p>The description is printed below the glyph. You may pass an anonymous subroutine to <b>-description</b>, in which case the subroutine will be invoked with the feature as its single argument and is expected to return the string to use as the description. If you provide the numeric value &quot;1&quot; to <b>-description</b>, the description will be read off the feature's <b>source_tag()</b> method. To create a description with the text &quot;1&quot;, pass the string &quot;1 &quot;. (A 1 followed by a space).</p>
<p>In the case of ACEDB Ace::Sequence feature objects, the feature's <b>info()</b>, <b>Brief_identification()</b> and <b>Locus()</b> methods will be called to create a suitable description.</p>
<p>The <b>-strand_arrow</b> option, if true, requests that the glyph indicate which strand it is on, usually by drawing an arrowhead. Not all glyphs will respond to this request. For historical reasons, <b>-stranded</b> is a synonym for this option. Multisegmented features will draw an arrowhead on each component unless you specify a value of &quot;ends&quot; to -strand_arrow, in which case only the rightmost component (for + strand features) or the leftmost component (for - strand features) will have arrowheads.</p>
<p><b>sort_order</b>: By default, features are drawn with a layout based only on the position of the feature, assuring a maximal &quot;packing&quot; of the glyphs when bumped. In some cases, however, it makes sense to display the glyphs sorted by score or some other comparison, e.g. such that more &quot;important&quot; features are nearer the top of the display, stacked above less important features. The -sort_order option allows a few different built-in values for changing the default sort order (which is by &quot;left&quot; position): &quot;low_score&quot; (or &quot;high_score&quot;) will cause features to be sorted from lowest to highest score (or vice versa). &quot;left&quot; (or &quot;default&quot;) and &quot;right&quot; values will cause features to be sorted by their position in the sequence. &quot;longest&quot; (or &quot;shortest&quot;) will cause the longest (or shortest) features to be sorted first, and &quot;strand&quot; will cause the features to be sorted by strand: &quot;+1&quot; (forward) then &quot;0&quot; (unknown, or NA) then &quot;-1&quot; (reverse). Finally, &quot;name&quot; will sort by the display_name of the features.</p>
<p>In all cases, the &quot;left&quot; position will be used to break any ties. To break ties using another field, options may be strung together using a &quot;|&quot; character; e.g. &quot;strand|low_score|right&quot; would cause the features to be sorted first by strand, then score (lowest to highest), then by &quot;right&quot; position in the sequence.</p>
<p>Finally, a subroutine coderef with a $$ prototype can be provided. It will receive two <b>glyph</b> as arguments and should return -1, 0 or 1 (see Perl's <b>sort()</b> function for more information). For example, to sort a set of database search hits by bits (stored in the features' &quot;score&quot; fields), scaled by the log of the alignment length (with &quot;start&quot; position breaking any ties):</p>

<pre>  sort_order = sub ($$) {
    my ($glyph1,$glyph2) = @_;
    my $a = $glyph1-&gt;feature;
    my $b = $glyph2-&gt;feature;
    ( $b-&gt;score/log($b-&gt;length)
          &lt;=&gt;
      $a-&gt;score/log($a-&gt;length) )
          ||
    ( $a-&gt;start &lt;=&gt; $b-&gt;start )
  }
</pre>
<p>It is important to remember to use the $$ prototype as shown in the example. Otherwise Bio::Graphics will quit with an exception. The arguments are subclasses of Bio::Graphics::Glyph, not the features themselves. While glyphs implement some, but not all, of the feature methods, to be safe call the two glyphs' <b>feature()</b> methods in order to convert them into the actual features.</p>
<p>The '-always_sort' option, if true, will sort features even if bumping is turned off. This is useful if you would like overlapping features to stack in a particular order. Features towards the end of the list will overlay those towards the beginning of the sort order.</p>
<p>The <b>-hilite</b> option draws a colored box behind each feature using the indicated color. Typically you will pass it a code ref that returns a color name. For example:</p>

<pre>  -hilite =&gt; sub { my $name = shift-&gt;display_name; 
                   return 'yellow' if $name =~ /XYZ/ }
</pre>
<p>The <b>-no_subparts</b> option will prevent the glyph from searching its feature for subfeatures. This may enhance performance if you know in advance that none of your features contain subfeatures.</p> <h2>SUBCLASSING Bio::Graphics::Glyph</h2>
<p>By convention, subclasses are all lower-case. Begin each subclass with a preamble like this one:</p>

<pre> package Bio::Graphics::Glyph::crossbox;
 use strict;
 use base qw(Bio::Graphics::Glyph);
</pre>
<p>Then override the methods you need to. Typically, just the <b>draw()</b> method will need to be overridden. However, if you need additional room in the glyph, you may override <b>calculate_height()</b>, <b>calculate_left()</b> and <b>calculate_right()</b>. Do not directly override <b>height()</b>, <b>left()</b> and <b>right()</b>, as their purpose is to cache the values returned by their calculating cousins in order to avoid time-consuming recalculation.</p>
<p>A simple <b>draw()</b> method looks like this:</p>

<pre> sub draw {
  my $self = shift;
  $self-&gt;SUPER::draw(@_);
  my $gd = shift;
  # and draw a cross through the box
  my ($x1,$y1,$x2,$y2) = $self-&gt;calculate_boundaries(@_);
  my $fg = $self-&gt;fgcolor;
  $gd-&gt;line($x1,$y1,$x2,$y2,$fg);
  $gd-&gt;line($x1,$y2,$x2,$y1,$fg);
 }
</pre>
<p>This subclass draws a simple box with two lines criss-crossed through it. We first call our inherited <b>draw()</b> method to generate the filled box and label. We then call <b>calculate_boundaries()</b> to return the coordinates of the glyph, disregarding any extra space taken by labels. We call <b>fgcolor()</b> to return the desired foreground color, and then call $gd-&gt;<b>line()</b> twice to generate the criss-cross.</p>
<p>For more complex <b>draw()</b> methods, see Bio::Graphics::Glyph::transcript and Bio::Graphics::Glyph::segments.</p>
<p>Please avoid using a specific image class (via &quot;use GD&quot; for example) within your glyph package. Instead, rely on the image package passed to the <b>draw()</b> method. This approach allows for future expansion of supported image classes without requiring glyph redesign. If you need access to the specific image classes such as Polygon, Image, or Font, generate them like such:</p>

<pre> sub draw {
  my $self = shift;
  my $image_class = shift;
  my $polygon_package = $self-&gt;polygon_package-&gt;new()
  ...
  }
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF::Feature, Ace::Sequence, Bio::Graphics::Panel, Bio::Graphics::Track, Bio::Graphics::Glyph::Factory, Bio::Graphics::Glyph::alignment, Bio::Graphics::Glyph::anchored_arrow, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::box, Bio::Graphics::Glyph::broken_line, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::christmas_arrow, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::dashed_line, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::dumbbell, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::ex, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::flag, Bio::Graphics::Glyph::gene, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::group, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::image, Bio::Graphics::Glyph::lightning, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::merge_parts, Bio::Graphics::Glyph::merged_alignment, Bio::Graphics::Glyph::minmax, Bio::Graphics::Glyph::oval, Bio::Graphics::Glyph::pentagram, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::processed_transcript, Bio::Graphics::Glyph::protein, Bio::Graphics::Glyph::ragged_ends, Bio::Graphics::Glyph::redgreen_box, Bio::Graphics::Glyph::redgreen_segment, Bio::Graphics::Glyph::repeating_shape, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::saw_teeth, Bio::Graphics::Glyph::segmented_keyglyph, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::so_transcript, Bio::Graphics::Glyph::span, Bio::Graphics::Glyph::splice_site, Bio::Graphics::Glyph::stackedplot, Bio::Graphics::Glyph::ternary_plot, Bio::Graphics::Glyph::text_in_box, Bio::Graphics::Glyph::three_letters, Bio::Graphics::Glyph::tic_tac_toe, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::track, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::Graphics::Glyph::two_bolts, Bio::Graphics::Glyph::wave, Bio::Graphics::Glyph::weighted_arrow, Bio::Graphics::Glyph::whiskerplot, Bio::Graphics::Glyph::xyplot</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
