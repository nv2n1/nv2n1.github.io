---
title: "Ace::Graphics::Glyph(3)"
name: "ace-graphics-glyph"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-glyph/"
description: "Ace::Graphics::Glyph – Base class for Ace::Graphics::Glyph objects"
---

<p>Ace::Graphics::Glyph – Base class for Ace::Graphics::Glyph objects</p> <h2>SYNOPSIS</h2>
<pre><code>See Ace::Graphics::Panel.</code></pre><h2>DESCRIPTION</h2>
<p>Ace::Graphics::Glyph is the base class for all glyph objects. Each glyph is a wrapper around an Ace::Sequence::Feature object, knows how to render itself on an Ace::Graphics::Panel, and has a variety of configuration variables.</p>
<p>End developers will not ordinarily work directly with Ace::Graphics::Glyph, but may want to subclass it for customized displays.</p> <h2>METHODS</h2>
<p>This section describes the class and object methods for Ace::Graphics::Glyph.</p> <h3>CONSTRUCTORS</h3>
<p>Ace::Graphics::Glyph objects are constructed automatically by an Ace::Graphics::GlyphFactory, and are not usually created by end-developer code.</p>
<dl> 
<dt>$glyph = Ace::Graphics::Glyph-&gt;new(-feature=&gt;$feature,-factory=&gt;$factory)</dt> 
<dd>Given a sequence feature, creates an Ace::Graphics::Glyph object to display it. The -feature argument points to the Ace::Sequence::Feature object to display. -factory indicates an Ace::Graphics::GlyphFactory object from which the glyph will fetch all its run-time configuration information. <p>A standard set of options are recognized. See OPTIONS.</p> </dd>
</dl> <h3>OBJECT METHODS</h3>
<p>Once a glyph is created, it responds to a large number of methods. In this section, these methods are grouped into related categories.</p>
<p>Retrieving glyph context:</p>
<dl> 
<dt>$factory = $glyph-&gt;factory</dt> 
<dd>Get the Ace::Graphics::GlyphFactory associated with this object. This cannot be changed once it is set.</dd> 
<dt>$feature = $glyph-&gt;feature</dt> 
<dd>Get the sequence feature associated with this object. This cannot be changed once it is set.</dd>
</dl>
<p>Retrieving glyph options:</p>
<dl> 
<dt>$fgcolor = $glyph-&gt;fgcolor</dt> 
 
<dt>$bgcolor = $glyph-&gt;bgcolor</dt> 
 
<dt>$fontcolor = $glyph-&gt;fontcolor</dt> 
 
<dt>$fillcolor = $glyph-&gt;fillcolor</dt> 
<dd>These methods return the configured foreground, background, font and fill colors for the glyph in the form of a GD::Image color index.</dd> 
<dt>$width = $glyph-&gt;width</dt> 
<dd>Return the maximum width allowed for the glyph. Most glyphs will be smaller than this.</dd> 
<dt>$font = $glyph-&gt;font</dt> 
<dd>Return the font for the glyph.</dd> 
<dt>$option = $glyph-&gt;option($option)</dt> 
<dd>Return the value of the indicated option.</dd> 
<dt>$index = $glyph-&gt;color($color)</dt> 
<dd>Given a symbolic or #RRGGBB-form color name, returns its GD index.</dd>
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
<p>These methods are called by Ace::Graphics::Track during the layout process:</p>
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
</dl>
<p>These methods are useful utility routines:</p>
<dl> 
<dt>$pixels = $glyph-&gt;map_pt($bases);</dt> 
<dd>Map the indicated base position, given in base pair units, into pixels, using the current scale and glyph position.</dd> 
<dt>$glyph-&gt;filled_box($gd,$x1,$y1,$x2,$y2)</dt> 
<dd>Draw a filled rectangle with the appropriate foreground and fill colors, and pen width onto the GD::Image object given by $gd, using the provided rectangle coordinates.</dd> 
<dt>$glyph-&gt;filled_oval($gd,$x1,$y1,$x2,$y2)</dt> 
<dd>As above, but draws an oval inscribed on the rectangle.</dd>
</dl> <h3>OPTIONS</h3>
<p>The following options are standard among all Glyphs. See individual glyph pages for more options.</p>

<pre>  Option      Description               Default
  ------      -----------               -------
  -fgcolor    Foreground color          black
  -outlinecolor                         black
              Synonym for -fgcolor
  -bgcolor    Background color          white
  -fillcolor  Interior color of filled  turquoise
              images
  -linewidth  Width of lines drawn by   1
                    glyph
  -height     Height of glyph           10
  -font       Glyph font                gdSmallFont
  -label      Whether to draw a label   false
</pre>
<p>You may pass an anonymous subroutine to -label, in which case the subroutine will be invoked with the feature as its single argument. The subroutine must return a string to render as the label.</p> <h2>SUBCLASSING Ace::Graphics::Glyph</h2>
<p>By convention, subclasses are all lower-case. Begin each subclass with a preamble like this one:</p>

<pre> package Ace::Graphics::Glyph::crossbox;
 use strict;
 use vars '@ISA';
 @ISA = 'Ace::Graphics::Glyph';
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
<p>For more complex <b>draw()</b> methods, see Ace::Graphics::Glyph::transcript and Ace::Graphics::Glyph::segments.</p> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence, Ace::Sequence::Feature, Ace::Graphics::Panel, Ace::Graphics::Track, Ace::Graphics::Glyph::anchored_arrow, Ace::Graphics::Glyph::arrow, Ace::Graphics::Glyph::box, Ace::Graphics::Glyph::primers, Ace::Graphics::Glyph::segments, Ace::Graphics::Glyph::toomany, Ace::Graphics::Glyph::transcript,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
