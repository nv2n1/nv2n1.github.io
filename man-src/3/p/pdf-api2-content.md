---
title: "PDF::API2::Content(3)"
name: "pdf-api2-content"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-content/"
description: "PDF::API2::Content – Methods for adding graphics and text to a PDF"
---

<p>PDF::API2::Content – Methods for adding graphics and text to a PDF</p> <h2>SYNOPSIS</h2>
<pre><code>    # Start with a PDF page (new or opened)
    my $pdf = PDF::API2-&gt;new();
    my $page = $pdf-&gt;page();
    # Add a new content object
    my $content = $page-&gt;graphics();
    my $content = $page-&gt;text();
    # Then call the methods below to add graphics and text to the page.</code></pre><h2>COORDINATE TRANSFORMATIONS</h2>
<p>The methods in this section change the coordinate system for the current content object relative to the rest of the document.</p>
<p>Changes to the coordinate system only affect subsequent paths or text.</p>
<p>A call to any of the methods in this section resets the coordinate system before applying its changes, unless the &quot;relative&quot; option is set.</p> <h3>translate</h3>
<pre>    $content = $content-&gt;translate($x, $y);
</pre>
<p>Moves the origin along the x and y axes.</p> <h3>rotate</h3>
<pre>    $content = $content-&gt;rotate($degrees);
</pre>
<p>Rotates the coordinate system counter-clockwise.</p>
<p>Use a negative argument to rotate clockwise.</p> <h3>scale</h3>
<pre>    $content = $content-&gt;scale($x, $y);
</pre>
<p>Scales (stretches) the coordinate systems along the x and y axes. A value of 1 for either $x or $y represents 100% scale (i.e. no change).</p> <h3>skew</h3>
<pre>    $content = $content-&gt;skew($a, $b);
</pre>
<p>Skews the coordinate system by $a degrees (counter-clockwise) from the x axis and $b degrees (clockwise) from the y axis.</p> <h3>transform</h3>
<pre>    $content = $content-&gt;transform(
        translate =&gt; [$x, $y],
        rotate    =&gt; $degrees,
        scale     =&gt; [$x, $y],
        skew      =&gt; [$a, $b],
        repeat    =&gt; $boolean,
    );
</pre>
<p>Performs multiple coordinate transformations, in the order recommended by the PDF specification (translate, rotate, scale, then skew). Omitted options will be unchanged.</p>
<p>If &quot;repeat&quot; is true and if this is not the first call to a transformation method, the previous transformation will be performed again, modified by any other provided arguments.</p> <h3>matrix</h3>
<pre>    $graphics = $graphics-&gt;matrix($a, $b, $c, $d, $e, $f);
    ($a, $b, $c, $d, $e, $f) = $text-&gt;matrix($a, $b, $c, $d, $e, $f);
</pre>
<p>Sets the current transformation matrix manually. Unless you have a particular need to enter transformations manually, you should use the &quot;transform&quot; method instead.</p>
<p>The return value differs based on whether the caller is a graphics content object or a text content object.</p> <h2>GRAPHICS STATE</h2> <h3>save</h3>
<pre>    $content = $content-&gt;save();
</pre>
<p>Saves the current graphics state on a stack.</p> <h3>restore</h3>
<pre>    $content = $content-&gt;restore();
</pre>
<p>Restores the most recently saved graphics state, removing it from the stack.</p> <h3>line_width</h3>
<pre>    $content = $content-&gt;line_width($points);
</pre>
<p>Sets the width of the stroke in points.</p> <h3>line_cap</h3>
<pre>    $content = $content-&gt;line_cap($style);
</pre>
<p>Sets the shape that will be used at the ends of open subpaths (and dashes, if any) when they are stroked.</p>
<ul> <li>&quot;butt&quot; or 0 = Butt Cap, default <p>The stroke ends at the end of the path, with no projection.</p> </li> <li>&quot;round&quot; or 1 = Round Cap) <p>An arc is drawn around the end of the path with a diameter equal to the line width, and is filled in.</p> </li> <li>&quot;square&quot; or 2 = Projecting Square Cap <p>The stroke continues past the end of the path for half the line width.</p> </li>
</ul> <h3>line_join</h3>
<pre>    $content = $content-&gt;line_join($style);
</pre>
<p>Sets the style of join to be used at corners of a path.</p>
<ul> <li>&quot;miter&quot; or 0 = Miter Join, default <p>The outer edges of the stroke extend until they meet, up to the limit specified below. If the limit would be surpassed, a bevel join is used instead.</p> </li> <li>&quot;round&quot; or 1 = Round Join <p>A circle with a diameter equal to the linewidth is drawn around the corner point, producing a rounded corner.</p> </li> <li>&quot;bevel&quot; or 2 = Bevel Join <p>A triangle is drawn to fill in the notch between the two strokes.</p> </li>
</ul> <h3>miter_limit</h3>
<pre>    $content = $content-&gt;miter_limit($ratio);
</pre>
<p>Sets the miter limit when the line join style is a miter join.</p>
<p>The $ratio is the maximum length of the miter (inner to outer corner) divided by the line width. Any miter above this ratio will be converted to a bevel join. The practical effect is that lines meeting at shallow angles are chopped off instead of producing long pointed corners.</p>
<p>There is no documented default miter limit.</p> <h3>line_dash_pattern</h3>
<pre>    # Solid line
    $content = $content-&gt;line_dash_pattern();
    # Equal length lines and gaps
    $content = $content-&gt;line_dash_pattern($length);
    # Specified line and gap lengths
    $content = $content-&gt;line_dash_pattern($line1, $gap1, $line2, $gap2, ...);
    # Offset the starting point
    $content = $content-&gt;line_dash_pattern(
        pattern =&gt; [$line1, $gap1, $line2, $gap2, ...],
        offset =&gt; $points,
    );
</pre>
<p>Sets the line dash pattern.</p>
<p>If called without any arguments, a solid line will be drawn.</p>
<p>If called with one argument, the dashes and gaps will have equal lengths.</p>
<p>If called with two or more arguments, the arguments represent alternating dash and gap lengths.</p>
<p>If called with a hash of arguments, a dash phase may be set, which specifies the distance into the pattern at which to start the dash.</p> <h3>flatness_tolerance</h3>
<pre>    $content = $content-&gt;flatness_tolerance($tolerance);
</pre>
<p>Sets the maximum distance in device pixels between the mathematically correct path for a curve and an approximation constructed from straight line segments.</p>
<p>$tolerance is an integer between 0 and 100, where 0 represents the device's default flatness tolerance.</p> <h3>egstate</h3>
<pre>    $content = $content-&gt;egstate($object);
</pre>
<p>Adds a PDF::API2::Resource::ExtGState object containing a set of graphics state parameters.</p> <h2>PATH CONSTRUCTION (DRAWING)</h2>
<p>Note that paths will not appear until a path painting method is called (&quot;stroke&quot;, &quot;fill&quot;, or &quot;paint&quot;).</p> <h3>move</h3>
<pre>    $content = $content-&gt;move($x, $y);
</pre>
<p>Starts a new path at the specified coordinates.</p> <h3>line</h3>
<pre>    $content = $content-&gt;line($x, $y);
</pre>
<p>Extends the path in a line from the current coordinates to the specified coordinates.</p> <h3>hline</h3>
<pre>    $content = $content-&gt;hline($x);
</pre>
<p>Extends the path in a horizontal line from the current position to the specified x coordinate.</p> <h3>vline</h3>
<pre>    $content = $content-&gt;vline($x);
</pre>
<p>Extends the path in a vertical line from the current position to the specified y coordinate.</p> <h3>polyline</h3>
<pre>    $content = $content-&gt;polyline($x1, $y1, $x2, $y2, ...);
</pre>
<p>Extends the path from the current position in one or more straight lines.</p> <h3>curve</h3>
<pre>    $content = $content-&gt;curve($cx1, $cy1, $cx2, $cy2, $x, $y);
</pre>
<p>Extends the path in a curve from the current point to &quot;($x, $y)&quot;, using the two specified points to create a cubic Bezier curve.</p> <h3>spline</h3>
<pre>    $content = $content-&gt;spline($cx1, $cy1, $x, $y);
</pre>
<p>Extends the path in a curve from the current point to &quot;($x, $y)&quot;, using the two specified points to create a spline.</p> <h3>arc</h3>
<pre>    $content = $content-&gt;arc($x, $y, $major, $minor, $a, $b);
</pre>
<p>Extends the path along an arc of an ellipse centered at &quot;[$x, $y]&quot;. $major and $minor represent the axes of the ellipse, and the arc moves from $a degrees to $b degrees.</p> <h3>close</h3>
<pre>    $content = $content-&gt;close();
</pre>
<p>Closes the current path by extending a line from the current position to the starting position.</p> <h2>SHAPE CONSTRUCTION (DRAWING)</h2>
<p>The following are convenience methods for drawing closed paths.</p>
<p>Note that shapes will not appear until a path painting method is called (&quot;stroke&quot;, &quot;fill&quot;, or &quot;paint&quot;).</p> <h3>rectangle</h3>
<pre>    $content = $content-&gt;rectangle($x1, $y1, $x2, $y2);
</pre>
<p>Creates a new rectangle-shaped path, between the two points &quot;[$x1, $y1]&quot; and &quot;[$x2, $y2]&quot;.</p> <h3>circle</h3>
<pre>    $content = $content-&gt;circle($x, $y, $radius);
</pre>
<p>Creates a new circular path centered on &quot;[$x, $y]&quot; with the specified radius.</p> <h3>ellipse</h3>
<pre>    $content = $content-&gt;ellipse($x, $y, $major, $minor);
</pre>
<p>Creates a new elliptical path centered on &quot;[$x, $y]&quot; with the specified major and minor axes.</p> <h3>pie</h3>
<pre>    $content = $content-&gt;pie($x, $y, $major, $minor, $a, $b);
</pre>
<p>Creates a new wedge-shaped path from an ellipse centered on &quot;[$x, $y]&quot; with the specified major and minor axes, extending from $a degrees to $b degrees.</p> <h2>PATH PAINTING (DRAWING)</h2> <h3>stroke_color</h3>
<pre>    $content-&gt;stroke_color($color, @arguments);
</pre>
<p>Sets the stroke color, which is black by default.</p>

<pre>    # Use a named color
    $content-&gt;stroke_color('blue');
    # Use an RGB color (start with '#')
    $content-&gt;stroke_color('#FF0000');
    # Use a CMYK color (start with '%')
    $content-&gt;stroke_color('%FF000000');
    # Use a spot color with 100% coverage.
    my $spot = $pdf-&gt;colorspace('spot', 'PANTONE Red 032 C', '#EF3340');
    $content-&gt;stroke_color($spot, 1.0);
</pre>
<p>RGB and CMYK colors can have one-byte, two-byte, three-byte, or four-byte values for each color, depending on the level of precision needed. For instance, cyan can be given as %F000 or %FFFF000000000000.</p> <h3>fill_color</h3>
<pre>    $content-&gt;fill_color($color, @arguments);
</pre>
<p>Sets the fill color, which is black by default. Arguments are the same as in &quot;stroke_color&quot;.</p> <h3>stroke</h3>
<pre>    $content = $content-&gt;stroke();
</pre>
<p>Strokes the current path.</p> <h3>fill</h3>
<pre>    $content = $content-&gt;fill(rule =&gt; $rule);
</pre>
<p>Fills the current path.</p>
<p>$rule describes which areas are filled in when the path intersects with itself.</p>
<ul> <li>nonzero (default) <p>Use the nonzero winding number rule. This tends to mean that the entire area enclosed by the path is filled in, with some exceptions depending on the direction of the path.</p> </li> <li>even-odd <p>Use the even-odd rule. This tends to mean that the presence of fill alternates each time the path is intersected.</p> </li>
</ul>
<p>See PDF specification 1.7 section 8.5.3.3, Filling, for more details.</p> <h3>paint</h3>
<pre>    $content = $content-&gt;paint(rule =&gt; $rule);
</pre>
<p>Fills and strokes the current path. $rule is as described in &quot;fill&quot;.</p> <h3>clip</h3>
<pre>    $content = $content-&gt;clip(rule =&gt; $rule);
</pre>
<p>Modifies the current clipping path (initially the entire page) by intersecting it with the current path following the next path-painting command. $rule is as described in &quot;fill&quot;.</p> <h3>end</h3>
<pre>    $content = $content-&gt;end();
</pre>
<p>Ends the current path without filling or stroking. This is used primarily for the side effect of changing the current clipping path.</p> <h2>EXTERNAL OBJECTS</h2> <h3>object</h3>
<pre>    $content = $content-&gt;object($object, $x, $y, $scale_x, $scale_y);
</pre>
<p>Places an image or other external object (a.k.a. XObject) on the page in the specified location.</p>
<p>If $x and $y are omitted, the object will be placed at &quot;[0, 0]&quot;.</p>
<p>For images, $scale_x and $scale_y represent the width and height of the image on the page in points. If $scale_x is omitted, it will default to 72 pixels per inch. If $scale_y is omitted, the image will be scaled proportionally based on the image dimensions.</p>
<p>For other external objects, the scale is a multiplier, where 1 (the default) represents 100% (i.e. no change).</p>
<p>If coordinate transformations have been made (see Coordinate Transformations above), the position and scale will be relative to the updated coordinates.</p>
<p>If no coordinate transformations are needed, this method can be called directly from the PDF::API2::Page object instead.</p> <h2>TEXT STATE</h2>
<p>All of the following parameters that take a size are applied before any scaling takes place, so you don't need to adjust values to counteract scaling.</p> <h3>font</h3>
<pre>    $content = $content-&gt;font($font, $size);
</pre>
<p>Sets the font and font size. $font is an object created by calling &quot;font&quot; in PDF::API2 to add the font to the document.</p>

<pre>    my $pdf = PDF::API2-&gt;new();
    my $page = $pdf-&gt;page();
    my $text = $page-&gt;text();
    my $font = $pdf-&gt;font('Helvetica');
    $text-&gt;font($font, 24);
    $text-&gt;position(72, 720);
    $text-&gt;text('Hello, World!');
    $pdf-&gt;save('sample.pdf');
</pre> <h3>character_spacing</h3>
<pre>    $spacing = $content-&gt;character_spacing($spacing);
</pre>
<p>Sets the spacing between characters. This is initially zero.</p> <h3>word_spacing</h3>
<pre>    $spacing = $content-&gt;word_spacing($spacing);
</pre>
<p>Sets the spacing between words. This is initially zero (i.e. just the width of the space).</p>
<p>Word spacing might only affect simple fonts and composite fonts where the space character is a single-byte code. This is a limitation of the PDF specification at least as of version 1.7 (see section 9.3.3). It's possible that a later version of the specification will support word spacing in fonts that use multi-byte codes.</p> <h3>hscale</h3>
<pre>    $scale = $content-&gt;hscale($scale);
</pre>
<p>Sets/gets the percentage of horizontal text scaling. Enter a scale greater than 100 to stretch text, less than 100 to squeeze text, or 100 to disable any existing scaling.</p> <h3>leading</h3>
<pre>    $leading = $content-&gt;leading($leading);
</pre>
<p>Sets/gets the text leading, which is the distance between baselines. This is initially zero (i.e. the lines will be printed on top of each other).</p> <h3>render</h3>
<pre>    $mode = $content-&gt;render($mode);
</pre>
<p>Sets the text rendering mode.</p>
<ul> <li>0 = Fill text</li> <li>1 = Stroke text (outline)</li> <li>2 = Fill, then stroke text</li> <li>3 = Neither fill nor stroke text (invisible)</li> <li>4 = Fill text and add to path for clipping</li> <li>5 = Stroke text and add to path for clipping</li> <li>6 = Fill, then stroke text and add to path for clipping</li> <li>7 = Add text to path for clipping</li>
</ul> <h3>rise</h3>
<pre>    $distance = $content-&gt;rise($distance);
</pre>
<p>Adjusts the baseline up or down from its current location. This is initially zero.</p>
<p>Use this to create superscripts or subscripts (usually with an adjustment to the font size as well).</p> <h2>TEXT PLACEMENT</h2> <h3>position</h3>
<pre>    # Set
    $content = $content-&gt;position($x, $y);
    # Get
    ($x, $y) = $content-&gt;position();
</pre>
<p>If called with arguments, moves to the start of the current line of text, offset by $x and $y.</p>
<p>If called without arguments, returns the current position of the cursor (before the effects of any coordinate transformation methods).</p> <h3>crlf</h3>
<pre>    $content = $content-&gt;crlf();
</pre>
<p>Moves to the start of the next line, based on the &quot;leading&quot; setting.</p>
<p>If leading isn't set, a default distance of 120% of the font size will be used.</p> <h3>text</h3>
<pre>    my $width = $content-&gt;text($text, %options);
</pre>
<p>Places text on the page. Returns the width of the text in points.</p>
<p>Options:</p>
<ul> <li>align <p>One of &quot;left&quot; (default), &quot;center&quot;, or &quot;right&quot;. Text will be placed such that it begins, is centered on, or ends at the current text position, respectively.</p> <p>In each case, the position will then be moved to the end of the text.</p> </li> <li>indent <p>Indents the text by the number of points.</p> <p>If &quot;align&quot; is set to anything other than &quot;left&quot;, this setting will be ignored.</p> </li> <li>underline <p>Underlines the text. The value may be one of the following:</p> </li>
</ul> <ul> <li>auto <p>Determines the underline distance from the text based on the font and font size.</p> </li> <li>$distance <p>Manually set the underline distance in points. A positive distance moves the line downward.</p> </li> <li>[$distance, $thickness, ...] <p>Manually set both the underline distance and line thickness, both in points.</p> <p>Repeat these arguments to include multiple underlines.</p> </li>
</ul>  <h3>text_justified</h3>
<pre>    my $width = $content-&gt;text_justified($text, $width, %options);
</pre>
<p>As &quot;text&quot;, filling the specified width by adjusting the space between words.</p> <h3>paragraph</h3>
<pre>    # Scalar context
    $overflow_text = $content-&gt;paragraph($text, $width, $height, %options);
    # Array context
    ($overflow, $height) = $content-&gt;paragraph($text, $width, $height, %options);
</pre>
<p>Fills the rectangle with as much of the provided text as will fit.</p>
<p>In array context, returns the remaining text (if any) of the positioned text and the remaining (unused) height. In scalar context, returns the remaining text (if any).</p>
<p>Line spacing follows &quot;leading&quot;, if set, or 120% of the font size by default.</p>
<p><b>Options</b></p>
<ul> <li>align <p>Specifies the alignment for each line of text. May be set to &quot;left&quot; (default), &quot;center&quot;, &quot;right&quot;, or &quot;justified&quot;.</p> </li> <li>align-last <p>Specifies the alignment for the last line of justified text. May be set to &quot;left&quot; (default), &quot;center&quot;, &quot;right&quot;, or &quot;justified&quot;.</p> </li> <li>underline <p>As described in &quot;text&quot;.</p> </li>
</ul> <h3>text_width</h3>
<pre>    my $width = $content-&gt;text_width($line, %overrides);
</pre>
<p>Returns the width of a line of text based on the current text state attributes. These can optionally be overridden:</p>

<pre>    my $width = $content-&gt;text_width($line,
        font =&gt; $font,
        size =&gt; $size,
        character_spacing =&gt; $spacing,
        word_spacing =&gt; $spacing,
        hscale =&gt; $scale,
    );
</pre> <h2>MIGRATION</h2>
<p>See &quot;MIGRATION&quot; in PDF::API2 for an overview.</p>
<dl> 
<dt>transform(%hyphen_prefixed_options);</dt> 
<dd>Remove hyphens from option names (&quot;-translate&quot; becomes &quot;translate&quot;, etc.).</dd> 
<dt>transform_rel</dt> 
<dd>Replace with &quot;transform&quot;, setting option &quot;repeat&quot; to true. Remove hyphens from the names of other options.</dd> 
<dt>linewidth</dt> 
<dd>Replace with &quot;line_width&quot;.</dd> 
<dt>linecap</dt> 
<dd>Replace with &quot;line_cap&quot;.</dd> 
<dt>linejoin</dt> 
<dd>Replace with &quot;line_join&quot;.</dd> 
<dt>meterlimit</dt> 
 
<dt>miterlimit</dt> 
<dd>Replace with &quot;miter_limit&quot;.</dd> 
<dt>linedash</dt> 
<dd>Replace with &quot;line_dash_pattern&quot;. Remove hyphens from option names. Rename &quot;-shift&quot; to &quot;offset&quot;.</dd> 
<dt>flatness</dt> 
<dd>Replace with &quot;flatness_tolerance&quot;.</dd> 
<dt>poly</dt> 
<dd>Replace with &quot;move&quot; (first two arguments) and &quot;polyline&quot; (remaining arguments).</dd> 
<dt>endpath</dt> 
<dd>Replace with &quot;end&quot;.</dd> 
<dt>rect</dt> 
<dd>Replace with &quot;rectangle&quot;, converting the $w (third) and $h (fourth) arguments to the X and Y values of the upper-right corner:  <pre>    # Old
    $content-&gt;rect($x, $y, $w, $h);
    # New
    $content-&gt;rectangle($x, $y, $x + $w, $y + $h);
    </pre> </dd> 
<dt>rectxy</dt> 
<dd>Replace with &quot;rectangle&quot;.</dd> 
<dt><b>fill</b>(1)</dt> 
<dd>Replace with &quot;$content-&gt;fill(rule =&gt; 'even-odd')&quot;.</dd> 
<dt>fillstroke</dt> 
<dd>Replace with &quot;paint&quot;.</dd> 
<dt><b>clip</b>(1)</dt> 
<dd>Replace with &quot;$content-&gt;clip(rule =&gt; 'even-odd')&quot;.</dd> 
<dt>image</dt> 
 
<dt>formimage</dt> 
<dd>Replace with &quot;object&quot;.</dd> 
<dt>charspace</dt> 
<dd>Replace with &quot;character_spacing&quot;.</dd> 
<dt>wordspace</dt> 
<dd>Replace with &quot;word_spacing&quot;.</dd> 
<dt>hspace</dt> 
<dd>Replace with &quot;hscale&quot;.</dd> 
<dt>lead</dt> 
<dd>Replace with &quot;leading&quot;.</dd> 
<dt>distance</dt> 
<dd>Replace with &quot;position&quot;.</dd> 
<dt>cr</dt> 
<dd>Replace with either &quot;position&quot; (if called with arguments) or &quot;crlf&quot; (if called without arguments).</dd> 
<dt>nl</dt> 
<dd>Replace with &quot;crlf&quot;.</dd> 
<dt>text(%hyphen_prefixed_options)</dt> 
<dd>Remove initial hyphens from option names.</dd> 
<dt>text_center</dt> 
<dd>Replace with &quot;text&quot;, setting &quot;align&quot; to &quot;center&quot;.</dd> 
<dt>text_right</dt> 
<dd>Replace with &quot;text&quot;, setting &quot;align&quot; to &quot;right&quot;.</dd> 
<dt>paragraph(%hyphen_prefixed_options)</dt> 
<dd>Remove initial hyphens from option names. &quot;-align-last&quot; becomes &quot;align-last&quot;.</dd> 
<dt>section</dt> 
 
<dt>paragraphs</dt> 
<dd>Replace with &quot;paragraph&quot;.</dd> 
<dt>advancewidth</dt> 
<dd>Replace with &quot;text_width&quot;.</dd>
</dl>
