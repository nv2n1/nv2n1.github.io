---
title: "GD::Text::Align(3)"
name: "gd-text-align"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-text-align/"
description: "GD::Text::Align – Draw aligned strings"
---

<p>GD::Text::Align – Draw aligned strings</p> <h2>SYNOPSIS</h2>
<pre><code>  use GD;
  use GD::Text::Align;
  my $gd = GD::Image-&gt;new(800,600);
  # allocate colours, do other things.
  my $align = GD::Text::Align-&gt;new($gd
    valign =&gt; 'top',
    halign =&gt; 'right',
  );
  $align-&gt;set_font('arial', 12);
  $align-&gt;set_text('some string');
  @bb = $align-&gt;bounding_box(200, 400, PI/3);
  # you can do things based on the bounding box here
  $align-&gt;draw(200, 400, PI/3);</code></pre><h2>DESCRIPTION</h2>
<p>GD::Text::Align provides an object that draws a string aligned to a coordinate at an angle.</p>
<p>For builtin fonts only two angles are valid: 0 and PI/2. All other angles will be converted to one of these two.</p> <h2>METHODS</h2>
<p>This class inherits everything from GD::Text. I will only discuss the methods and attributes here that are not discussed there, or that have a different interface or behaviour. Methods directly inherited include &quot;set_text&quot; and &quot;set_font&quot;.</p> <h3>GD::Text::Align-&gt;new($gd_object, attrib =&gt; value, ...)</h3>
<p>Create a new object. The first argument to new has to be a valid GD::Image object. The other arguments will be passed on to the set method.</p> <h3>$align-&gt;set(attrib =&gt; value, ...)</h3>
<p>Set an attribute. Valid attributes are the ones discussed in GD::Text and:</p>
<dl> 
<dt>valign, halign</dt> 
<dd>Vertical and horizontal alignment of the string. See also set_valign and set_halign.</dd> 
<dt>colour, color</dt> 
<dd>Synonyms. The colour to use to draw the string. This should be the index of the colour in the GD::Image object's palette. The default value is the last colour in the GD object's palette at the time of the creation of $align.</dd>
</dl> <h3>$align-&gt;get(attribute)</h3>
<p>Get the value of an attribute. Valid attributes are all the attributes mentioned in GD::Text, the attributes mentioned under the &quot;set&quot; method and</p>
<dl> 
<dt>x, y and angle</dt> 
<dd>The x and y coordinate and the angle to be used. You can only do this after a call to the draw or bounding_box methods. Note that these coordinates are not necessarily the same ones that were passed in. Instead, they are the coordinates from where the GD methods will start drawing. I doubt that this is very useful to anyone.</dd>
</dl>
<p>Note that while you can set the colour with both 'color' and 'colour', you can only get it as 'colour'. Sorry, but such is life in Australia.</p> <h3>$align-&gt;set_valign(value)</h3>
<p>Set the vertical alignment of the string to one of 'top', 'center', 'base' or 'bottom'. For builtin fonts the last two are the same. The value 'base' denotes the baseline of a TrueType font. Returns true on success, false on failure.</p> <h3>$align-&gt;set_halign(value)</h3>
<p>Set the horizontal alignment of the string to one of 'left', 'center', or 'right'. Returns true on success, false on failure.</p> <h3>$align-&gt;set_align(valign, halign)</h3>
<p>Set the vertical and horizontal alignment. Just here for convenience. See also &quot;set_valign&quot; and &quot;set_halign&quot;. Returns true on success, false on failure.</p> <h3>$align-&gt;draw(x, y, angle)</h3>
<p>Draw the string at coordinates <i>x</i>, <i>y</i> at an angle <i>angle</i> in radians. The x and y coordinate become the pivot around which the string rotates.</p>
<p>Note that for the builtin GD fonts the only two valid angles are 0 and PI/2.</p>
<p>Returns the bounding box of the drawn string (see bounding_box()).</p> <h3>$align-&gt;bounding_box(x, y, angle)</h3>
<p>Return the bounding box of the string to draw. This returns an eight-element list (exactly like the GD::Image-&gt;stringTTF method):</p>

<pre>  (x1,y1) lower left corner
  (x2,y2) lower right corner
  (x3,y3) upper right corner
  (x4,y4) upper left corner
</pre>
<p>Note that upper, lower, left and right are relative to the string, not to the canvas.</p>
<p>The bounding box can be used to make decisions about whether to move the string or change the font size prior to actually drawing the string.</p> <h2>NOTES</h2>
<p>As with all Modules for Perl: Please stick to using the interface. If you try to fiddle too much with knowledge of the internals of this module, you may get burned. I may change them at any time.</p>
<p>You can only use TrueType fonts with version of GD &gt; 1.20, and then only if compiled with support for this. If you attempt to do it anyway, you will get errors.</p>
<p>In the following, terms like 'top', 'upper', 'left' and the like are all relative to the string to be drawn, not to the canvas.</p> <h2>BUGS</h2>
<p>Any bugs inherited from GD::Text.</p> <h2>COPYRIGHT</h2>
<p>copyright 1999 Martien Verbruggen (mgjv@comdyn.com.au)</p> <h2>SEE ALSO</h2>
<p>GD, GD::Text, GD::Text::Wrap</p>
