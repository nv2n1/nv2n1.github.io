---
title: "Imager::Font::BBox(3)"
name: "imager-font-bbox"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-font-bbox/"
description: "Imager::Font::BBox – objects representing the bounding box of a string."
---

<p>Imager::Font::BBox – objects representing the bounding box of a string.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager::Font;
  # get the object
  my $font = Imager::Font-&gt;new(...);
  my $bbox = $font-&gt;bounding_box(string=&gt;$text, size=&gt;$size);
  # methods
  my $start = $bbox-&gt;start_offset;
  my $left_bearing = $bbox-&gt;left_bearing;
  my $right_bearing = $bbox-&gt;right_bearing;
  my $end = $bbox-&gt;end_offset;
  my $gdescent = $box-&gt;global_descent;
  my $gascent = $bbox-&gt;global_ascent;
  my $ascent = $bbox-&gt;ascent;
  my $decent = $bbox-&gt;descent;
  my $total_width = $bbox-&gt;total_width;
  my $fheight = $bbox-&gt;font_height;
  my $theight = $bbox-&gt;text_height;
  my $display_width = $bbox-&gt;display_width;</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class are returned by the Imager::Font <b>bounding_box()</b> method when it is called in scalar context.</p>
<p>This will hopefully make the information from this method more accessible.</p> <h2>METHODS</h2>
<dl> 
<dt><b>start_offset()</b></dt> 
 
<dt>neg_width</dt> 
 
<dt>left_bearing</dt> 
<dd>Returns the horizontal offset from the selected drawing location to the left edge of the first character drawn. If this is positive, the first glyph is to the right of the drawing location. <p>The alias <b>neg_width()</b> is present to match the <b>bounding_box()</b> documentation for list context.</p> <p>The alias <b>left_bearing()</b> is present to match font terminology.</p> </dd> 
<dt><b>advance_width()</b></dt> 
<dd>The advance width of the string, if the driver supports that, otherwise the same as end_offset.</dd> 
<dt>right_bearing</dt> 
<dd>The distance from the right of the last glyph to the end of the advance point. <p>If the glyph overflows the right side of the advance width this value is negative.</p> </dd> 
<dt>display_width</dt> 
<dd>The distance from the left-most pixel of the left-most glyph to the right-most pixel of the right-most glyph. <p>Equals advance_width - left_bearing - right_bearing (and implemented that way.)</p> </dd> 
<dt><b>global_descent()</b></dt> 
<dd>The lowest position relative to the font baseline that any character in the font reaches in the character cell. Normally negative. <p>At least one font we've seen has reported a positive number for this.</p> </dd> 
<dt><b>global_ascent()</b></dt> 
<dd>The highest position relative to the font baseline that any character in the font reaches in the character cell. Normally positive.</dd> 
<dt><b>descent()</b></dt> 
<dd>The lowest position relative to the font baseline that any character in the supplied string reaches. Negative when any character's glyph reaches below the baseline.</dd> 
<dt><b>ascent()</b></dt> 
<dd>The highest position relative to the font baseline that any character in the supplied string reaches. Positive if any character's glyph reaches above the baseline.</dd> 
<dt><b>font_height()</b></dt> 
<dd>The maximum displayed height of any string using this font.</dd> 
<dt><b>text_height()</b></dt> 
<dd>The displayed height of the supplied string.</dd>
</dl> <h2>OBSOLETE METHODS</h2>
<p>These methods include bugs kept for backwards compatibility and shouldn't be used in new code.</p>
<dl> 
<dt><b>total_width()</b></dt> 
<dd>The total displayed width of the string. <p>New code should use <b>display_width()</b>.</p> <p>This depends on <b>end_offset()</b>, and is limited by it's backward compatibility.</p> </dd> 
<dt>end_offset</dt> 
 
<dt>pos_width</dt> 
<dd>The offset from the selected drawing location to the right edge of the last character drawn. Should always be positive. <p>You can use the alias <b>pos_width()</b> if you are used to the <b>bounding_box()</b> documentation for list context.</p> <p>For backwards compatibility this method returns the maximum of the advance width and the offset of the right edge of the last glyph.</p> </dd>
</dl> <h2>INTERNAL FUNCTIONS</h2>
<dl> 
<dt>new(...)</dt> 
<dd>Called by Imager::Font-&gt;<b>bounding_box()</b> to create the object.</dd>
</dl> <h2>BUGS</h2>
<p>Doesn't reproduce the functionality that you get using the x and y parameters to Imager::Font-&gt;<b>bounding_box()</b>. I considered:</p>

<pre>  my ($left, $top, $right, $bottom) = $box-&gt;offset(x=&gt;$x, y=&gt;$y)
</pre>
<p>but this is about as clumsy as the original.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@develop-help.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3), <b>Imager::Font</b>(3)</p>
