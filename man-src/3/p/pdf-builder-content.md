---
title: "PDF::Builder::Content(3)"
name: "pdf-builder-content"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-content/"
description: "PDF::Builder::Content – Methods for adding graphics and text to a PDF"
---

<p>PDF::Builder::Content – Methods for adding graphics and text to a PDF</p>
<p>Inherits from PDF::Builder::Basic::PDF::Dict</p> <h2>SYNOPSIS</h2>
<pre><code>    # Start with a PDF page (new or opened)
    my $pdf = PDF::Builder-&gt;new();
    my $page = $pdf-&gt;page();
    # Add new content object(s)
    my $content = $page-&gt;graphics();  # or gfx()
    #   and/or (as separate object name)
    my $content = $page-&gt;text();
    # Then call the methods below to add graphics and text to the page.
    # Note that negative coordinates can have unpredictable effects, so
    # keep your coordinates non-negative!</code></pre><p>These methods add content to streams output for text or graphics objects. Unless otherwise restricted by a check that we are in or out of text mode, many methods listed here apply equally to text and graphics streams. It is possible that there are some which have no effect in one stream type or the other, but are currently lacking a check to prevent them from being inserted into an inapplicable stream.</p><h2>METHODS</h2>
<p>All public methods listed, <i>except as otherwise noted,</i> return $self, for ease of chaining calls.</p> <h3>Coordinate Transformations</h3>
<p>The methods in this section change the coordinate system for the current content object relative to the rest of the document. <b>Note:</b> the changes are relative to the <i>original</i> page coordinates (and thus, absolute), not to the previous position! Thus, &quot;translate(10, 10); translate(10, 10);&quot; ends up only moving the origin to &quot;[10, 10]&quot;, rather than to &quot;[20, 20]&quot;. There is one call, transform_rel(), which makes your changes <i>relative</i> to the previous position.</p>
<p>If you call more than one of these methods, the PDF specification recommends calling them in the following order: translate, rotate, scale, skew. Each change builds on the last, and you can get unexpected results when calling them in a different order.</p>
<p><b>CAUTION:</b> a <i>text</i> object ($content) behaves a bit differently. Individual translate, rotate, scale, and skew calls <i>cancel out</i> any previous settings. If you want to combine multiple transformations for text, use the &quot;transform&quot; call.</p>
<p><i>translate</i></p>

<pre>    $content-&gt;translate($dx,$dy)
</pre>

<p>Moves the origin along the x and y axes to $dx and $dy respectively.</p>
<p><i>rotate</i></p>

<pre>    $content-&gt;rotate($degrees)
</pre>

<p>Rotates the coordinate system counter-clockwise (anti-clockwise) around the current origin. Use a negative argument to rotate clockwise. Note that 360 degrees will be treated as 0 degrees.</p><p><b>Note:</b> Unless you have already moved (translated) the origin, it is, and will remain, at the lower left corner of the visible sheet. It will <i>not</i> automatically shift to another corner. For example, a rotation of +90 degrees (counter-clockwise) will leave the entire visible sheet in negative Y territory (0 at the left edge, -original_width at the right edge), while X remains in positive territory (0 at bottom, +original_height at the top edge).</p>
<p>This rotate() call permits any angle. Do not confuse it with the <i>page</i> rotation &quot;rotate&quot; call, which only permits increments of 90 degrees (with opposite sign!), but <i>does</i> shift the origin to another corner of the sheet.</p> <p><i>scale</i></p>

<pre>    $content-&gt;scale($sx,$sy)
</pre>

<p>Scales (stretches) the coordinate systems along the x and y axes. Separate multipliers are provided for x and y.</p>
<p><i>skew</i></p>

<pre>    $content-&gt;skew($skx,$sky)
</pre>

<p>Skews the coordinate system by $skx degrees (counter-clockwise/anti-clockwise) from the x axis <i>and</i> $sky degrees (clockwise) from the y axis. Note that 360 degrees will be treated the same as 0 degrees.</p>
<p><i>transform</i></p>

<pre>    $content-&gt;transform(%opts)
</pre>

<p>Use one or more of the given %opts:</p>
<pre>    $content-&gt;transform(
        'translate' =&gt; [$dx,$dy],
        'rotate'    =&gt; $degrees,
        'scale'     =&gt; [$sx,$sy],
        'skew'      =&gt; [$skx,$sky],
        'matrix'    =&gt; [$a, $b, $c, $d, $e, $f],
        'point'     =&gt; [$x,$y]
        'repeat'    =&gt; $boolean
    )
</pre>
<p>A six element list may be given (&quot;matrix&quot;) for a further transformation matrix:</p>

<pre>    $a = cos(rot) * scale factor for X 
    $b = sin(rot) * tan(skew for X)
    $c = -sin(rot) * tan(skew for Y)
    $d = cos(rot) * scale factor for Y 
    $e = translation for X
    $f = translation for Y
</pre>
<p>Performs multiple coordinate transformations in one call, in the order recommended by the PDF specification (translate, rotate, scale, skew). This is equivalent to making each transformation separately, <i>in the</i> <i>indicated order</i>. A matrix of 6 values may also be given (&quot;matrix&quot;). The transformation matrix is updated. A &quot;point&quot; may be given (a point to be multiplied [transformed] by the completed matrix). Omitted options will be unchanged.</p>
<p>If &quot;repeat&quot; is true, and if this is not the first call to a transformation method, the previous transformation will be performed again, modified by any other provided arguments.</p> <p><i>transform_rel</i></p>

<pre>    $content-&gt;transform_rel(%opts)
</pre>

<p>Makes transformations similarly to &quot;transform&quot;, except that it <i>adds</i> to the previously set values, rather than <i>replacing</i> them (except for <i>scale</i>, which <b>multiplies</b> the new values with the old).</p><p>Unlike &quot;transform&quot;, &quot;matrix&quot; and &quot;point&quot; are not supported.</p> <p><i>matrix</i></p>

<pre>    $content-&gt;matrix($a, $b, $c, $d, $e, $f)
</pre>

<p><i>(Advanced)</i> Sets the current transformation matrix manually. Unless you have a particular need to enter transformations manually, you should use the &quot;transform&quot; method instead.</p>
<pre>    $a = cos(rot) * scale factor for X 
    $b = sin(rot) * tan(skew for X)
    $c = -sin(rot) * tan(skew for Y)
    $d = cos(rot) * scale factor for Y 
    $e = translation for X
    $f = translation for Y
</pre>
<p>In text mode, the text matrix is <b>returned</b>. In graphics mode, $self is <b>returned</b>.</p> <h3>Graphics State Parameters</h3>
<p>The following calls also affect the <b>text</b> state.</p>
<p><i>linewidth, line_width</i></p>

<pre>    $content-&gt;linewidth($width)
</pre>

<p>Sets the width of the stroke (in points). This is the line drawn in graphics mode, or the <i>outline</i> of a character in text mode (with appropriate &quot;render&quot; mode). If no $width is given, the current setting is <b>returned</b>. If the width is being set, $self is <b>returned</b> so that calls may be chained.</p><p><b>Alternate name:</b> &quot;line_width&quot;</p>
<p>This is provided for compatibility with PDF::API2.</p> <p><i>linecap, line_cap</i></p>

<pre>    $content-&gt;linecap($style)
</pre>

<p>Sets the style to be used at the end of a stroke. This applies to lines which come to a free-floating end, <i>not</i> to &quot;joins&quot; (&quot;corners&quot;) in polylines (see &quot;linejoin&quot;).</p><p><b>Alternate name:</b> &quot;line_cap&quot;</p>
<p>This is provided for compatibility with PDF::API2.</p>
<dl> 
<dt>&quot;butt&quot; or &quot;b&quot; or 0 = Butt Cap (default)</dt> 
<dd>The stroke ends at the end of the path, with no projection.</dd> 
<dt>&quot;round&quot; or &quot;r&quot; or 1 = Round Cap</dt> 
<dd>A semicircular arc is drawn around the end of the path with a diameter equal to the line width, and is filled in.</dd> 
<dt>&quot;square&quot; or &quot;s&quot; or 2 = Projecting Square Cap</dt> 
<dd>The stroke continues past the end of the path for half the line width.</dd>
</dl> <p>If no $style is given, the current setting is <b>returned</b>. If the style is being set, $self is <b>returned</b> so that calls may be chained.</p>
<p>Either a number or a string (case-insensitive) may be given.</p> <p><i>linejoin, line_join</i></p>

<pre>    $content-&gt;linejoin($style)
</pre>

<p>Sets the style of join to be used at corners of a path (within a multisegment polyline).</p><p><b>Alternate name:</b> &quot;line_join&quot;</p>
<p>This is provided for compatibility with PDF::API2.</p>
<dl> 
<dt>&quot;miter&quot; or &quot;m&quot; or 0 = Miter Join, default</dt> 
<dd>The outer edges of the strokes extend until they meet, up to the limit specified by <i>miterlimit</i>. If the limit would be surpassed, a <i>bevel</i> join is used instead. For a given linewidth, the more acute the angle is (closer to 0 degrees), the higher the ratio of miter length to linewidth will be, and that's what <i>miterlimit</i> controls -- a very &quot;pointy&quot; join is replaced by a bevel.</dd> 
<dt>&quot;round&quot; or &quot;r&quot; or 1 = Round Join</dt> 
<dd>A filled circle with a diameter equal to the <i>linewidth</i> is drawn around the corner point, producing a rounded corner. The arc will meet up with the sides of the line in a smooth tangent.</dd> 
<dt>&quot;bevel&quot; or &quot;b&quot; or 2 = Bevel Join</dt> 
<dd>A filled triangle is drawn to fill in the notch between the two strokes.</dd>
</dl> <p>If no $style is given, the current setting is <b>returned</b>. If the style is being set, $self is <b>returned</b> so that calls may be chained.</p>
<p>Either a number or a string (case-insensitive) may be given.</p> <p><i>miterlimit, miter_limit</i></p>

<pre>    $content-&gt;miterlimit($ratio)
</pre>

<p>Sets the miter limit when the line join style is a <i>miter</i> join.</p><p>The ratio is the maximum length of the miter (inner to outer corner) divided by the line width. Any miter above this ratio will be converted to a <i>bevel</i> join. The practical effect is that lines meeting at shallow angles are chopped off instead of producing long pointed corners.</p>
<p>The default miter limit is 10.0 (approximately 11.5 degree cutoff angle). The smaller the limit, the larger the cutoff angle.</p>
<p>If no $ratio is given, the current setting is <b>returned</b>. If the ratio is being set, $self is <b>returned</b> so that calls may be chained.</p>
<p><b>Alternate name:</b> &quot;miter_limit&quot;</p>
<p>This is provided for compatibility with PDF::API2. Long ago, in a distant galaxy, this method was misnamed <i>meterlimit</i>, but that was removed a while ago. Any code using that name should be updated!</p> <p><i>linedash, line_dash_pattern</i></p>

<pre>    $content-&gt;linedash()
    $content-&gt;linedash($length)
    $content-&gt;linedash($dash_length, $gap_length, ...)
    $content-&gt;linedash('pattern' =&gt; [$dash_length, $gap_length, ...], 'shift' =&gt; $offset)
</pre>

<p>Sets the line dash pattern.</p><p>If called without any arguments, a solid line will be drawn.</p>
<p>If called with one argument, the dashes and gaps (strokes and spaces) will have equal lengths.</p>
<p>If called with two or more arguments, the arguments represent alternating dash and gap lengths.</p>
<p>If called with a hash of arguments, the <i>pattern</i> array may have one or more elements, specifying the dash and gap lengths. A dash phase may be set (<i>shift</i>), which is a <b>positive integer</b> specifying the distance into the pattern at which to start the dashed line. Note that if you wish to give a <i>shift</i> amount, using &quot;shift&quot;, you need to use &quot;pattern&quot; instead of one or two elements.</p>
<p>If an <b>odd</b> number of dash array elements are given, the list is repeated by the reader software to form an even number of elements (pairs).</p>
<p>If a single argument of <b>-1</b> is given, the current setting is <b>returned</b>. This is an array consisting of two elements: an anonymous array containing the dash pattern (default: empty), and the shift (offset) amount (default: 0). It may be used directly in a <b>linedash()</b> call, as linedash will recognize the special pattern [ array, number ].</p>
<p>If the dash pattern is being <i>set</i>, $self is <b>returned</b> so that calls may be chained.</p>
<p><b>Alternate name:</b> &quot;line_dash_pattern&quot;</p>
<p>This is provided for compatibility with PDF::API2.</p> <p><i>flatness, flatness_tolerance</i></p>

<pre>    $content-&gt;flatness($tolerance)
</pre>

<p><i>(Advanced)</i> Sets the maximum variation in output pixels when drawing curves. The defined range of $tolerance is 0 to 100, with 0 meaning <i>use</i> <i>the device default flatness</i>. According to the PDF specification, you should not try to force visible line segments (the curve's approximation); results will be unpredictable. Usually, results for different flatness settings will be indistinguishable to the eye.</p><p>The $tolerance value is silently clamped to be between 0 and 100.</p>
<p>If no $tolerance is given, the current setting is <b>returned</b>. If the tolerance is being set, $self is <b>returned</b> so that calls may be chained.</p>
<p><b>Alternate name:</b> &quot;flatness_tolerance&quot;</p>
<p>This is provided for compatibility with PDF::API2.</p> <p><i>egstate</i></p>

<pre>    $content-&gt;egstate($object)
</pre>

<p><i>(Advanced)</i> Adds an Extended Graphic State <b>object</b> containing additional state parameters.</p> <h3>Path Construction (Drawing)</h3>
<p><i>move</i></p>

<pre>    $content-&gt;move($x,$y)
</pre>

<p>Starts a new path at the specified coordinates. Note that multiple x,y pairs <i>can</i> be given, although this isn't that useful (only the last pair would have an effect).</p>
<p><i>close</i></p>

<pre>    $content-&gt;close()
</pre>

<p>Closes and ends the current path by extending a line from the current position to the starting position.</p>
<p><i>Straight line constructs</i></p>
<p><b>Note:</b> None of these will actually be <i>visible</i> until you call &quot;stroke&quot;, &quot;fill&quot;, or &quot;fillstroke&quot;. They are merely setting up the path to draw.</p>
<p>line</p>

<pre>    $content-&gt;line($x,$y)
    $content-&gt;line($x,$y, $x2,$y2,...)
</pre>

<p>Extends the path in a line from the <i>current</i> coordinates to the specified coordinates, and updates the current position to be the new coordinates.</p><p>Multiple additional &quot;[$x,$y]&quot; pairs are permitted, to draw joined multiple line segments. Note that this is <b>not</b> equivalent to a polyline (see &quot;poly&quot;), because the first &quot;[$x,$y]&quot; pair in a polyline is a <i>move</i> operation. Also, the &quot;linecap&quot; setting will be used rather than the &quot;linejoin&quot; setting for treating the ends of segments.</p> <p>hline, vline</p>

<pre>    $content-&gt;hline($x)
    $content-&gt;vline($y)
</pre>

<p>Shortcuts for drawing horizontal and vertical lines from the current position. They are like line(), but to the new x and current y (&quot;hline&quot;), or to the the current x and new y (&quot;vline&quot;).</p>
<p>polyline</p>

<pre>    $content-&gt;polyline($x1,$y1, ..., $xn,$yn)
</pre>

<p>This is a shortcut for creating a polyline path from the current position. It extends the path in line segments along the specified coordinates. The current position is changed to the last &quot;[$x,$y]&quot; pair given.</p><p>A critical distinction between the &quot;polyline&quot; method and the &quot;poly&quot; method is that in this (&quot;polyline&quot;), the first pair of coordinates are treated as a <i>draw</i> order (unlike the <i>move</i> order in &quot;poly&quot;).</p>
<p>Thus, while this is provided for compatibility with PDF::API2, it is <i>not</i> really an alias or alternate name for &quot;poly&quot;!</p> <p>poly</p>

<pre>    $content-&gt;poly($x1,$y1, ..., $xn,$yn)
</pre>

<p>This is a shortcut for creating a polyline path. It moves to &quot;[$x1,$y1]&quot;, and then extends the path in line segments along the specified coordinates. The current position is changed to the last &quot;[$x,$y]&quot; pair given.</p><p>The difference between a polyline and a &quot;line&quot; with multiple &quot;[$x,$y]&quot; pairs is that the first pair in a polyline are a <i>move</i>, while in a line they are a <i>draw</i>. Also, &quot;line_join&quot; instead of &quot;line_cap&quot; is used to control the appearance of the ends of line segments.</p>
<p>A critical distinction between the &quot;polyline&quot; method and the &quot;poly&quot; method is that in this (&quot;poly&quot;), the first pair of coordinates are treated as a <i>move</i> order.</p> <p>rectangle</p>

<pre>    $content = $content-&gt;rectangle($x1, $y1, $x2, $y2)
</pre>

<p>Creates a new rectangle-shaped path, between the two corner points &quot;[$x1, $y1]&quot; and &quot;[$x2, $y2]&quot;. The corner points are swapped if necessary, to make &quot;1&quot; the lower left and &quot;2&quot; the upper right (x2 &gt; x1 and y2 &gt; y1). The object (here, $content) is returned, to permit chaining.</p><p><b>Note</b> that this is <i>not</i> an alias or alternate name for &quot;rect&quot;. It handles only one rectangle, and takes corner coordinates for corner &quot;2&quot;, rather than the width and height.</p> <p>rect</p>

<pre>    $content = $content-&gt;rect($x,$y, $w,$h)
    $content = $content-&gt;rect($x1,$y1, $w1,$h1, ..., $xn,$yn, $wn,$hn)
</pre>

<p>This creates paths for one or more rectangles, with their lower left points at &quot;[$x,$y]&quot; and specified widths (+x direction) and heights (+y direction). Negative widths and heights are permitted, which draw to the left (-x) and below (-y) the given corner point, respectively. The current position is changed to the &quot;[$x,$y]&quot; of the last rectangle given. Note that this is the <i>starting</i> point of the rectangle, not the end point. The object (here, $content) is returned, to permit chaining.</p><p><b>Note</b> that this differs from the &quot;rectangle&quot; method in that multiple rectangles may be drawn in one call, and the second pair for each rectangle are the width and height, not the opposite corner coordinates.</p> <p>rectxy</p>

<pre>    $content-&gt;rectxy($x1,$y1, $x2,$y2)
</pre>

<p>This creates a rectangular path, with &quot;[$x1,$y1]&quot; and &quot;[$x2,$y2]&quot; specifying <i>opposite</i> corners. They can be Lower Left and Upper Right, <i>or</i> Upper Left and Lower Right, in either order, so long as they are diagonally opposite each other. The current position is changed to the &quot;[$x1,$y1]&quot; (first) pair.</p><p>This is not <i>quite</i> an alias or alternate name for &quot;rectangle&quot;, as it permits the corner points to be specified in any order.</p> <p><i>Curved line constructs</i></p>
<p><b>Note:</b> None of these will actually be <i>visible</i> until you call &quot;stroke&quot;, &quot;fill&quot;, or &quot;fillstroke&quot;. They are merely setting up the path to draw.</p>
<p>circle</p>

<pre>    $content-&gt;circle($xc,$yc, $radius)
</pre>

<p>This creates a circular path centered on &quot;[$xc,$yc]&quot; with the specified radius. It does <b>not</b> change the current position.</p>
<p>ellipse</p>

<pre>    $content-&gt;ellipse($xc,$yc, $rx,$ry)
</pre>

<p>This creates a closed elliptical path centered on &quot;[$xc,$yc]&quot;, with axis radii (semidiameters) specified by $rx (x axis) and $ry (y axis), respectively. It does not change the current position.</p>
<p>arc</p>

<pre>    $content-&gt;arc($xc,$yc, $rx,$ry, $alpha,$beta, $move, $dir)
    $content-&gt;arc($xc,$yc, $rx,$ry, $alpha,$beta, $move)
</pre>

<p>This extends the path along an arc of an ellipse centered at &quot;[$xc,$yc]&quot;. The semidiameters of the elliptical curve are $rx (x axis) and $ry (y axis), respectively, and the arc sweeps from $alpha degrees to $beta degrees. The current position is then set to the endpoint of the arc.</p><p>Set $move to a <i>true</i> value if this arc is the beginning of a new path instead of the continuation of an existing path. Either way, the current position will be updated to the end of the arc. Use &quot;$rx == $ry&quot; for a circular arc.</p>
<p>The optional $dir arc sweep direction defaults to 0 (<i>false</i>), for a counter-clockwise/anti-clockwise sweep. Set to 1 (<i>true</i>) for a clockwise sweep.</p> <p>pie</p>

<pre>    $content-&gt;pie($xc,$yc, $rx,$ry, $alpha,$beta, $dir)
    $content-&gt;pie($xc,$yc, $rx,$ry, $alpha,$beta)
</pre>

<p>Creates a pie-shaped path from an ellipse centered on &quot;[$xc,$yc]&quot;. The x-axis and y-axis semidiameters of the ellipse are $rx and $ry, respectively, and the arc sweeps from $alpha degrees to $beta degrees. It does not change the current position. Depending on the sweep angles and direction, this can draw either the pie &quot;slice&quot; or the remaining pie (with slice removed). Use &quot;$rx == $ry&quot; for a circular pie. Use a different &quot;[$xc,$yc]&quot; for the slice, to offset it from the remaining pie.</p><p>The optional $dir arc sweep direction defaults to 0 (<i>false</i>), for a counter-clockwise/anti-clockwise sweep. Set to 1 (<i>true</i>) for a clockwise sweep.</p>
<p>This is a shortcut to draw a section of elliptical (or circular) arc and connect it to the center of the ellipse or circle, to form a pie shape.</p> <p>curve</p>

<pre>    $content-&gt;curve($cx1,$cy1, $cx2,$cy2, $x,$y)
</pre>

<p>This extends the path in a curve from the current point to &quot;[$x,$y]&quot;, using the two specified <i>control</i> points to create a <b>cubic Bezier curve</b>, and updates the current position to be the new point (&quot;[$x,$y]&quot;).</p><p>Within a <b>text</b> object, the text's baseline follows the Bezier curve.</p>
<p>Note that while multiple sets of three &quot;[x,y]&quot; pairs are permitted, these are treated as <i>independent</i> cubic Bezier curves. There is no attempt made to smoothly blend one curve into the next!</p> <p>qbspline, spline</p>

<pre>    $content-&gt;qbspline($cx1,$cy1, $x,$y)
</pre>

<p>This extends the path in a curve from the current point to &quot;[$x,$y]&quot;, using the two specified points to create a quadratic Bezier curve, and updates the current position to be the new point.</p><p>Internally, these splines are one or more cubic Bezier curves (see &quot;curve&quot;) with the two control points synthesized from the two given points (a control point and the end point of a <i>quadratic</i> Bezier curve).</p>
<p>Note that while multiple sets of two &quot;[x,y]&quot; pairs are permitted, these are treated as <i>independent</i> quadratic Bezier curves. There is no attempt made to smoothly blend one curve into the next!</p>
<p>Further note that this &quot;spline&quot; does not match the common definition of a spline being a <i>continuous</i> curve passing <i>through</i> <b>all</b> the given points! It is a piecewise non-continuous cubic Bezier curve. Use with care, and do not make assumptions about splines for you or your readers. You may wish to use the &quot;bspline&quot; call to have a continuously smooth spline to pass through all given points.</p>
<p>Pairs of points (control point and end point) are consumed in a loop. If one point or coordinate is left over at the end, it is discarded (as usual practice for excess data to a routine). There is no check for duplicate points or other degeneracies.</p>
<p><b>Alternate name:</b> &quot;spline&quot;</p>
<p>This method is still named &quot;spline&quot; in PDF::API2, so for compatibility, that name is usable here. Since there are both quadratic and cubic splines available in PDF, it is preferred to use more descriptive names such as &quot;qbspline&quot; and &quot;cbspline&quot; to minimize confusion.</p> <p>bspline, cbspline</p>

<pre>    $content-&gt;bspline($ptsRef, %opts)
</pre>

<p>This extends the path in a curve from the current point to the end of a list of coordinate pairs in the array referenced by $ptsRef. Smoothly continuous cubic Bezier splines are used to create a curve that passes through <i>all</i> the given points. Multiple control points are synthesized; they are not supplied in the call. The current position is updated to the last point.</p><p>Internally, these splines are one cubic Bezier curve (see &quot;curve&quot;) per pair of input points, with the two control points synthesized from the tangent through each point as set by the polyline that would connect each point to its neighbors. The intent is that the resulting curve should follow reasonably closely a polyline that would connect the points, and should avoid any major excursions. See the discussions below for the handling of the control points at the endpoints (current point and last input point). The point at the end of the last line or curve drawn becomes the new current point.</p>
<p>Options %opts:</p> <dl> 
<dt>'firstseg' =&gt; '<i>mode</i>'</dt> 
<dd>where <i>mode</i> is</dd>
</dl> <dl> 
<dt>curve</dt> 
<dd>This is the <b>default</b> behavior. This forces the first segment (from the current point to the first given point) to be drawn as a cubic Bezier curve. This means that the direction of the curve coming off the current point is unconstrained (it will end up being a reflection of the tangent at the first given point).</dd> 
<dt>line1</dt> 
<dd>This forces the first segment (from the current point to the first given point) to be drawn as a curve, with the tangent at the current point to be constrained as parallel to the polyline segment.</dd> 
<dt>line2</dt> 
<dd>This forces the first segment (from the current point to the first given point) to be drawn as a line segment. This also sets the tangent through the first given point as a continuation of the line, as well as constraining the direction of the line at the current point.</dd> 
<dt>constraint1</dt> 
<dd>This forces the first segment (from the current point to the first given point) to <b>not</b> be drawn, but to be an invisible curve (like mode=line1) to leave the tangent at the first given point unconstrained. A <i>move</i> will be made to the first given point, and the current point is otherwise ignored.</dd> 
<dt>constraint2</dt> 
<dd>This forces the first segment (from the current point to the first given point) to <b>not</b> be drawn, but to be an invisible line (like mode=line2) to constrain the tangent at the first given point. A <i>move</i> will be made to the first given point, and the current point is otherwise ignored.</dd>
</dl> 
<dl> 
<dt>'lastseg' =&gt; '<i>mode</i>'</dt> 
<dd>where <i>mode</i> is</dd>
</dl> <dl> 
<dt>curve</dt> 
<dd>This is the <b>default</b> behavior. This forces the last segment (to the last given input point) to be drawn as a cubic Bezier curve. This means that the direction of the curve going to the last point is unconstrained (it will end up being a reflection of the tangent at the next-to-last given point).</dd> 
<dt>line1</dt> 
<dd>This forces the last segment (to the last given input point) to be drawn as a curve with the the tangent through the last given point parallel to the polyline segment, thus constraining the direction of the line at the last point.</dd> 
<dt>line2</dt> 
<dd>This forces the last segment (to the last given input point) to be drawn as a line segment. This also sets the tangent through the next-to-last given point as a back continuation of the line, as well as constraining the direction of the line at the last point.</dd> 
<dt>constraint1</dt> 
<dd>This forces the last segment (to the last given input point) to <b>not</b> be drawn, but to be an invisible curve (like mode=line1) to leave the tangent at the next-to-last given point unconstrained. The last given input point is ignored, and next-to-last point becomes the new current point.</dd> 
<dt>constraint2</dt> 
<dd>This forces the last segment (to the last given input point) to <b>not</b> be drawn, but to be an invisible line (like mode=line2) to constrain the tangent at the next-to-last given point. The last given input point is ignored, and next-to-last point becomes the new current point.</dd>
</dl> 
<dl> 
<dt>'ratio' =&gt; <i>n</i></dt> 
<dd><i>n</i> is the ratio of the length from a point to a control point to the length of the polyline segment on that side of the given point. It must be greater than 0.1, and the default is 0.3333 (1/3).</dd> 
<dt>'colinear' =&gt; '<i>mode</i>'</dt> 
<dd>This describes how to handle the middle segment when there are four or more colinear points in the input set. A <i>mode</i> of 'line' specifies that a line segment will be drawn between each of the interior colinear points. A <i>mode</i> of 'curve' (this is the default) will draw a Bezier curve between each of those points. <p>&quot;colinear&quot; applies only to interior runs of colinear points, between curves. It does not apply to runs at the beginning or end of the point list, which are drawn as line segments or linear constraints regardless of <i>firstseg</i> and <i>lastseg</i> settings.</p> </dd> 
<dt>'debug' =&gt; <i>N</i></dt> 
<dd>If <i>N</i> is 0 (the default), only the spline is returned. If it is greater than 0, a number of additional items will be drawn: (N&gt;0) the points, (N&gt;1) a green solid polyline connecting them, (N&gt;2) blue original tangent lines at each interior point, and (N&gt;3) red dashed lines and hollow points representing the Bezier control points.  </dd>
</dl>
<p><b>Special cases</b></p><p>Adjacent points which are duplicates are consolidated. An extra coordinate at the end of the input point list (not a full &quot;[x,y]&quot; pair) will, as usual, be ignored.</p> <dl> 
<dt>0 given points (after duplicate consolidation)</dt> 
<dd>This leaves only the current point (unchanged), so it is a no-op.</dd> 
<dt>1 given point (after duplicate consolidation)</dt> 
<dd>This leaves the current point and one point, so it is rendered as a line, regardless of %opt flags.</dd> 
<dt>2 given points (after duplicate consolidation)</dt> 
<dd>This leaves the current point, an intermediate point, and the end point. If the three points are colinear, two line segments will be drawn. Otherwise, both segments are curves (through the tangent at the intermediate point). If either end segment mode is requested to be a line or constraint, it is treated as a <b>line1</b> mode request instead.</dd> 
<dt><i>N</i> colinear points at beginning or end</dt> 
<dd><i>N</i> colinear points at beginning or end of the point set causes <i>N-1</i> line segments (&quot;line2&quot; or &quot;constraint2&quot;, regardless of the settings of &quot;firstseg&quot;, &quot;lastseg&quot;, and &quot;colinear&quot;.  </dd>
</dl>
<p><b>Alternate name:</b> &quot;cbspline&quot;</p><p>This is to emphasize that it is a <i>cubic</i> Bezier spline, as opposed to a <i>quadratic</i> Bezier spline (see &quot;qbspline&quot; above).</p> <p>bogen</p>

<pre>    $content-&gt;bogen($x1,$y1, $x2,$y2, $radius, $move, $larger, $reverse)
    $content-&gt;bogen($x1,$y1, $x2,$y2, $radius, $move, $larger)
    $content-&gt;bogen($x1,$y1, $x2,$y2, $radius, $move)
    $content-&gt;bogen($x1,$y1, $x2,$y2, $radius)
</pre>

<p>(<i>bogen</i> is German for <i>bow</i>, as in a segment (arc) of a circle. This is a segment of a circle defined by the intersection of two circles of a given radius, with the two intersection points as inputs. There are <b>four</b> possible resulting arcs, which can be selected with $larger and $reverse.)</p><p>This extends the path along an arc of a circle of the specified radius between &quot;[$x1,$y1]&quot; to &quot;[$x2,$y2]&quot;. The current position is then set to the endpoint of the arc (&quot;[$x2,$y2]&quot;).</p>
<p>Set $move to a <i>true</i> value if this arc is the beginning of a new path instead of the continuation of an existing path. Note that the default ($move = <i>false</i>) is <i>not</i> a straight line to <i>P1</i> and then the arc, but a blending into the curve from the current point. It will often <i>not</i> pass through <i>P1</i>!</p>
<p>Set $larger to a <i>true</i> value to draw the larger (&quot;outer&quot;) arc between the two points, instead of the smaller one. Both arcs are drawn <i>clockwise</i> from <i>P1</i> to <i>P2</i>. The default value of <i>false</i> draws the smaller arc. Note that the &quot;other&quot; circle's larger arc is used (the center point is &quot;flipped&quot; across the line between <i>P1</i> and <i>P2</i>), rather than using the &quot;remainder&quot; of the smaller arc's circle (which would necessitate reversing the direction of travel along the arc -- see $reverse).</p>
<p>Set $reverse to a <i>true</i> value to draw the mirror image of the specified arc (flip it over, so that its center point is on the other side of the line connecting the two points). Both arcs are drawn <i>counter-clockwise</i> from <i>P1</i> to <i>P2</i>. The default (<i>false</i>) draws clockwise arcs. An arc is <b>always</b> drawn from <i>P1</i> to <i>P2</i>; the direction (clockwise or counter-clockwise) may be chosen.</p>
<p>The $radius value cannot be smaller than <b>half</b> the distance from &quot;[$x1,$y1]&quot; to &quot;[$x2,$y2]&quot;. If it is too small, the radius will be set to half the distance between the points (resulting in an arc that is a semicircle). This is a silent error, as even if the points are correct, due to rounding etc. they may not fall <i>exactly</i> on the two circles.</p>
<p>You can think of &quot;looking&quot; from <i>P1</i> to <i>P2</i>. In the degenerate case, where the radius is exactly half the distance between the points, there is no difference between &quot;small&quot; and &quot;large&quot; arcs, and both circles will coincide with their center half way between <i>P1</i> and <i>P2</i>. Only the direction matters. Once the radius is any larger, the two circles become distinct. The primary circle is centered to your right, whose small arc is CW on your left; the secondary circle is centered to your left, whose small arc is CCW on your right. The &quot;large&quot; arcs are the arcs using the remainder of the circles: CW large is part of the left (secondary) circle, and CCW large is part of the right (primary) circle.</p> <h3>Path Painting (Drawing)</h3>
<p><i>stroke</i></p>

<pre>    $content-&gt;stroke()
</pre>

<p>Strokes the current path. That is, it is drawing solid or dashed <i>lines</i>, but <b>not</b> filling areas.</p>
<p><i>fill</i></p>

<pre>    $content-&gt;fill($use_even_odd_fill)
    $content-&gt;fill('rule' =&gt; $rule)
    $content-&gt;fill()  # use default nonzero rule
</pre>

<p>Fill the current path's enclosed <i>area</i>. It does <i>not</i> stroke the enclosing path around the area.</p><dl> 
<dt>$user_even_odd_fill = 0 or <i>false</i> (<b>default</b>)</dt> 
 
<dt>$rule = 'nonzero'</dt> 
<dd>If the path intersects with itself, the <i>nonzero</i> winding rule will be used to determine which part of the path is filled in. This basically fills in <i>everything</i> inside the path, except in some situations depending on the direction of the path.</dd> 
<dt>$user_even_odd_fill = 1 (non-zero value) or <i>true</i></dt> 
 
<dt>$rule = 'even-odd'</dt> 
<dd>If the path intersects with itself, the <i>even-odd</i> winding rule will be used to determine which part of the path is filled in. In most cases, this means that the filling state alternates each time the path is intersected. This basically will fill alternating closed sub-areas.</dd>
</dl> <p>See the PDF Specification, section 8.5.3.3 (in version 1.7), for more details on filling.</p>
<p>The &quot;rule&quot; parameter is added for PDF::API2 compatibility.</p> <p><i>fillstroke, paint, fill_stroke</i></p>

<pre>    $content-&gt;fillstroke($use_even_odd_fill)
    $content-&gt;fillstroke('rule' =&gt; $rule)
    $content-&gt;fillstroke()  # use default nonzero rule
</pre>

<p><b>Fill</b> the current path's enclosed <i>area</i> and then <b>stroke</b> the enclosing path around the area (possibly with a different color).</p><dl> 
<dt>$user_even_odd_fill = 0 or <i>false</i> (<b>default</b>)</dt> 
 
<dt>$rule = 'nonzero'</dt> 
<dd>If the path intersects with itself, the <i>nonzero</i> winding rule will be used to determine which part of the path is filled in. This basically fills in <i>everything</i> inside the path, except in some situations depending on the direction of the path.</dd> 
<dt>$user_even_odd_fill = 1 (non-zero value) or <i>true</i></dt> 
 
<dt>$rule = 'even-odd'</dt> 
<dd>If the path intersects with itself, the <i>even-odd</i> winding rule will be used to determine which part of the path is filled in. In most cases, this means that the filling state alternates each time the path is intersected. This basically will fill alternating closed sub-areas.</dd>
</dl> <p>See the PDF Specification, section 8.5.3.3 (in version 1.7), for more details on filling.</p>
<p>The &quot;rule&quot; parameter is added for PDF::API2 compatibility.</p>
<p><b>Alternate names:</b> &quot;paint&quot; and &quot;fill_stroke&quot;</p>
<p>&quot;paint&quot; is for compatibility with PDF::API2, while &quot;fill_stroke&quot; is added for compatibility with many other PDF::API2-related renamed methods.</p> <p><i>clip</i></p>

<pre>    $content-&gt;clip($use_even_odd_fill)
    $content-&gt;clip('rule' =&gt; $rule)
    $content-&gt;clip()  # use default nonzero rule
</pre>

<p>Modifies the current clipping path by intersecting it with the current path. Initially (a fresh page), the clipping path is the entire media. Each definition of a path, and a clip() call, intersects the new path with the existing clip path, so the resulting clip path is no larger than the new path, and may even be empty if the intersection is null.</p><dl> 
<dt>$user_even_odd_fill = 0 or <i>false</i> (<b>default</b>)</dt> 
 
<dt>$rule = 'nonzero'</dt> 
<dd>If the path intersects with itself, the <i>nonzero</i> winding rule will be used to determine which part of the path is included (clipped in or out). This basically includes <i>everything</i> inside the path, except in some situations depending on the direction of the path.</dd> 
<dt>$user_even_odd_fill = 1 (non-zero value) or <i>true</i></dt> 
 
<dt>$rule = 'even-odd'</dt> 
<dd>If the path intersects with itself, the <i>even-odd</i> winding rule will be used to determine which part of the path is included. In most cases, this means that the inclusion state alternates each time the path is intersected. This basically will include alternating closed sub-areas.</dd>
</dl> <p>It is common usage to make the endpath() call (<b>n</b>) after the clip() call, to clear the path (unless you want to reuse that path, such as to fill and/or stroke it to show the clip path). If you want to clip text glyphs, it gets rather complicated, as a clip port cannot be created within a text object (that will have an effect on text). See the object discussion in &quot;Rendering Order&quot; in PDF::Builder::Docs.</p>

<pre>    my $grfxC1 = $page-&gt;gfx();
    my $textC  = $page-&gt;text();
    my $grfxC2 = $page-&gt;gfx();
     ...
    $grfxC1-&gt;save();
    $grfxC1-&gt;endpath();
    $grfxC1-&gt;rect(...);
    $grfxC1-&gt;clip();
    $grfxC1-&gt;endpath();
     ...
    $textC-&gt;  output text to be clipped
     ...
    $grfxC2-&gt;restore();
</pre>
<p>The &quot;rule&quot; parameter is added for PDF::API2 compatibility.</p> <p><i>endpath, end</i></p>

<pre>    $content-&gt;endpath()
</pre>

<p>Ends the current path without explicitly enclosing it. That is, unlike &quot;close&quot;, there is <b>no</b> line segment drawn back to the starting position. This is often used to end the current path without filling or stroking, for the side effect of changing the current clipping path.</p><p><b>Alternate name:</b> &quot;end&quot;</p>
<p>This is provided for compatibility with PDF::API2. Do not confuse it with the &quot;$pdf-&gt;end()&quot; method!</p> <p><i>shade</i></p>

<pre>    $content-&gt;shade($shade, @coord)
</pre>

<p>Sets the shading matrix.</p><dl> 
<dt>$shade</dt> 
<dd>A hash reference that includes a name() method for the shade name.</dd> 
<dt>@coord</dt> 
<dd>An array of 4 items: X-translation, Y-translation, X-scaled and translated, Y-scaled and translated.</dd>
</dl>  <h3>Colors</h3>
<p><i>fillcolor, fill_color, strokecolor, stroke_color</i></p>

<pre>    $content-&gt;fillcolor($color)
    $content-&gt;strokecolor($color)
</pre>

<p>Sets the fill (enclosed area) or stroke (path) color. The interior of text characters are <i>filled</i>, and (<i>if</i> ordered by &quot;render&quot;) the outline is <i>stroked</i>.</p>
<pre>    # Use a named color
    # -&gt; RGB color model
    # there are many hundreds of named colors defined in 
    # PDF::Builder::Resource::Colors
    $content-&gt;fillcolor('blue');
    # Use an RGB color (# followed by 3, 6, 9, or 12 hex digits)
    # -&gt; RGB color model
    # This maps to 0-1.0 values for red, green, and blue
    $content-&gt;fillcolor('#FF0000');   # red
    # Use a CMYK color (% followed by 4, 8, 12, or 16 hex digits)
    # -&gt; CMYK color model
    # This maps to 0-1.0 values for cyan, magenta, yellow, and black
    $content-&gt;fillcolor('%FF000000');   # cyan
    # Note: you might wish to make use of packages such as 
    #  HashData::Color::PantoneToCMYK to map &quot;Pantone&quot; color names/codes to a 
    #  set of CMYK values
    # Use an HSV color (! followed by 3, 6, 9, or 12 hex digits)
    # -&gt; RGB color model
    # This maps to 0-360 degrees for the hue, and 0-1.0 values for 
    # saturation and value
    $content-&gt;fillcolor('!FF0000');
    # Use an HSL color (&amp; followed by 3, 6, 9, or 12 hex digits)
    # -&gt; L*a*b color model
    # This maps to 0-360 degrees for the hue, and 0-1.0 values for 
    # saturation and lightness. Note that 360 degrees = 0 degrees (wraps)
    $content-&gt;fillcolor('&amp;FF0000');
    # Use an L*a*b color ($ followed by 3, 6, 9, or 12 hex digits)
    # -&gt; L*a*b color model
    # This maps to 0-100 for L, -100 to 100 for a and b
    $content-&gt;fillcolor('$FF0000');
</pre>
<p>In all cases, if too few digits are given, the given digits are silently right-padded with 0's (zeros). If an incorrect number of digits are given, the next lowest number of expected digits are used, and the remaining digits are silently ignored.</p>

<pre>    # A single number between 0.0 (black) and 1.0 (white) is an alternate way
    # of specifying a gray scale.
    $content-&gt;fillcolor(0.5);
    # Three array elements between 0.0 and 1.0 is an alternate way of specifying
    # an RGB color.
    $content-&gt;fillcolor(0.3, 0.59, 0.11);
    # Four array elements between 0.0 and 1.0 is an alternate way of specifying
    # a CMYK color.
    $content-&gt;fillcolor(0.1, 0.9, 0.3, 1.0);
</pre>
<p>In all cases, if a number is less than 0, it is silently turned into a 0. If a number is greater than 1, it is silently turned into a 1. This &quot;clamps&quot; all values to the range 0.0-1.0.</p>

<pre>    # A single reference is treated as a pattern or shading space.
    # Two or more entries with the first element a Perl reference, is treated 
    # as either an indexed colorspace reference plus color-index(es), or 
    # as a custom colorspace reference plus parameter(s).
</pre>
<p>If no value was passed in, the current fill color (or stroke color) <i>array</i> is <b>returned</b>, otherwise $self is <b>returned</b>.</p>
<p><b>Alternate names:</b> &quot;fill_color&quot; and &quot;stroke_color&quot;.</p>
<p>These are provided for PDF::API2 compatibility.</p> <h3>External Objects</h3>
<p><i>image</i></p>

<pre>    $content-&gt;image($image_object, $x,$y, $width,$height)
    $content-&gt;image($image_object, $x,$y, $scale)
    $content-&gt;image($image_object, $x,$y)
    $content-&gt;image($image_object)
    # Example
    my $image_object = $pdf-&gt;image_jpeg($my_image_file);
    $content-&gt;image($image_object, 100, 200);
</pre>

<p>Places an image on the page in the specified location (specifies the lower left corner of the image). The default location is &quot;[0,0]&quot;.</p><p>If coordinate transformations have been made (see <i>Coordinate</i> <i>Transformations</i> above), the position and scale will be relative to the updated coordinates. Otherwise, &quot;[0,0]&quot; will represent the bottom left corner of the page, and $width and $height will be measured at 72dpi.</p>
<p>For example, if you have a 600x600 image that you would like to be shown at 600dpi (i.e., one inch square), set the width and height to 72. (72 Big Points is one inch)</p>
<p>If passed the output of image_svg(), image() will simply pass it on to the object() method, with adjusted parameters. Note that this usage requires that the &quot;width&quot; and &quot;height&quot; are replaced by &quot;scale_x&quot; and &quot;scale_y&quot; values (optionally).</p> <p><i>formimage</i></p>

<pre>    $content-&gt;formimage($form_object, $x,$y, $scaleX, $scaleY)
    $content-&gt;formimage($form_object, $x,$y, $scale)
    $content-&gt;formimage($form_object, $x,$y)
    $content-&gt;formimage($form_object)
</pre>

<p>Places an XObject on the page in the specified location (giving the lower left corner of the image) and scale (applied to the image's native height and width). If no scale is given, use 1 for both X and Y. If one scale is given, use for both X and Y. If two scales given, they are for (separately) X and Y. In general, you should not greatly distort an image by using greatly different scaling factors in X and Y, although it is now possible for when that effect is desirable. The &quot;$x,$y&quot; default is &quot;[0,0]&quot;.</p><p><b>Note</b> that while this method is named form <i>image</i>, it is also used for the pseudoimages created by the barcode routines. Images are naturally dimensionless (1 point square) and need at some point to be scaled up to the desired point size. Barcodes are naturally sized in points, and should be scaled at approximately <i>1</i>. Therefore, it would greatly overscale barcodes to multiply by image width and height <i>within</i> &quot;formimage&quot;, and require scaling of 1/width and 1/height in the call. So, we leave scaling alone within &quot;formimage&quot; and have the user manually scale <i>images</i> by the image width and height (in pixels) in the call to &quot;formimage&quot;.</p> <p><i>object</i></p>

<pre>    $content-&gt;object($object, $x,$y, $scale_x,$scale_y)
    $content-&gt;object($object, $x,$y, $scale)
    $content-&gt;object($object, $x,$y)
    $content-&gt;object($object)
</pre>

<p>Places an image or other external object (a.k.a. XObject) on the page in the specified location (giving the upper left corner of the object). Note that this positioning is <i>different</i> from image() and formimage(), which give the <i>lower left</i> corner!</p><p>Up to four optional arguments may be given, with their defaults as described below.</p>
<p>$x and $y are the <i>upper left</i> corner of the object. If they are omitted, the object will be placed with its <i>lower left</i> corner at &quot;[0, 0]&quot;. <b>Note</b> that if the object's bounding box has the fourth value (maximum ascender) greater than 0, you may need to subtract that value from &quot;y&quot; to get the desired vertical position! A typical application will have a bounding box of &quot;[0, -height, width, 0]&quot;, and no correction is needed. If the bounding box is &quot;[0, -max_descender, width, max_ascender]&quot;, you may need to add the correction.</p>
<p>For images, $scale_x and $scale_y represent the width and height of the image on the page, in points. If $scale_x is omitted, it will default to 72 pixels per inch. If $scale_y is omitted, the image will be scaled proportionally, based on the image dimensions.</p>
<p>For other external objects, including <b>SVG images</b>, the scale is a multiplier, where 1 (the default) represents 100% (i.e., no change).</p>
<p>If coordinate transformations have been made (see Coordinate Transformations above), the position and scale will be relative to the updated coordinates.</p>
<p>If no coordinate transformations are needed, this method can be called directly from the PDF::Builder::Page object instead.</p>
<p>If an SVG XObject array (output from image_svg()) is passed in, only the first [0th] element will be displayed. Any others will be ignored.</p> <h3>Text</h3>
<p><i>Text State Parameters</i></p>
<p>All of the following parameters that take a size are applied before any scaling takes place, so you don't need to adjust values to counteract scaling.</p>
<p>charspace, character_spacing, char_space</p>

<pre>    $spacing = $content-&gt;charspace($spacing)
</pre>

<p>Sets additional <b>horizontal</b> spacing between <b>characters</b> in a line. Vertical writing systems are not supported. This is in <i>points</i> and is initially zero. It may be positive to give an <i>expanded</i> effect to words, or it may be negative to give a <i>condensed</i> effect to words. If $spacing is given, the current setting is replaced by that value and $self is <b>returned</b> (to permit chaining). If $spacing is not given, the current setting is <b>returned</b>.</p><p>One use for character spacing is to adjust <i>tracking</i> in a line of text. It is common to adjust inter-word spacing (e.g., TeX &quot;glue&quot; length) to justify a line (see &quot;wordspace&quot;), but in cases where the result is words too close together (or too far apart), you may want to adjust tracking in order to force spaces back to a more &quot;reasonable&quot; standard size. For example, if you have a fairly &quot;loose&quot; line, with wide spaces between words, you could add a little character spacing between the letters of words, and shrink the spaces down to a more reasonable size. Don't overdo it, and make the words themselves difficult to read! You also would want to take care to &quot;drive&quot; the resulting spaces towards a consistent width throughout a document (or at least, a paragraph).</p>
<p>You may also choose to use character spacing for special effects, such as a high-level heading expanded with extra space. This is a decorative effect, and should be used with restraint.</p>
<p>Note that interword spaces (x20) <i>also</i> receive additional character space, in addition to any additional word space (&quot;wordspace&quot;) defined!</p>
<p><b>CAUTION:</b> be careful about using &quot;charspace&quot; if you are using a connected (&quot;script&quot;) font. This might include Arabic, Devanagari, Latin cursive handwriting, and so on. You don't want to leave gaps between characters, or cause overlaps. For such fonts and typefaces, you <i>may</i> need to explicitly set the &quot;charspace&quot; spacing to 0, if you have set it to non-zero elsewhere. PDF::Builder may not be able to determine that a given font is a connected script font, and automatically suppress non-zero character spacing.</p>
<p><b>Alternate names:</b> &quot;character_spacing&quot; and &quot;char_space&quot;</p>
<p><i>character_spacing</i> is provided for compatibility with PDF::API2, while <i>char_space</i> is provided to be consistent with many other method name changes in PDF::API2.</p> <p>wordspace, word_spacing, word_space</p>

<pre>    $spacing = $content-&gt;wordspace($spacing)
</pre>

<p>Sets additional <b>horizontal</b> spacing between <b>words</b> in a line. Vertical writing systems are not supported. This is in <i>points</i> and is initially zero (i.e., just the width of the space, without anything extra). It may be negative to close up sentences a bit. If $spacing is given, the current setting is replaced by that value and $self is <b>returned</b> (to permit chaining). If $spacing is not given, the current setting is <b>returned</b>.</p><p>See the note in &quot;charspace&quot; in regards to <i>tracking</i> adjustment, and its effect on &quot;wordspace&quot;. The two calls may often be used together for optimal results (although resulting in a somewhat increased PDF file size).</p>
<p>Note that it is a limitation of the PDF specification (as of version 1.7, section 9.3.3) that only spacing with an ASCII space (x20) is adjusted. Neither required blanks (xA0) nor any multiple-byte spaces (including thin and wide spaces) are currently adjusted. <b>However,</b> multiple <i>spaces</i> between words <i>each</i> are expanded. E.g., if you have a double x20 space between words, it will receive <i>twice</i> the expansion of a single space! Furthermore, character spacing (Tc) is also added to each space, in <i>addition</i> to word spacing (Tw).</p>
<p><b>alternate names:</b> &quot;word_spacing&quot; and &quot;word_space&quot;</p>
<p><i>word_spacing</i> is provided for compatibility with PDF::API2, while <i>word_space</i> is provided to be consistent with many other method name changes in PDF::API2.</p> <p>hscale</p>

<pre>    $scale = $content-&gt;hscale($scale)
</pre>

<p>Sets the percentage of horizontal text scaling (relative sizing, <i>not</i> spacing). This is initially 100 (percent, i.e., no scaling). A scale of greater than 100 will stretch the text, while less than 100 will compress it. If $scale is given, the current setting is replaced by that value and $self is <b>returned</b> (to permit chaining). If $scale is not given, the current setting is <b>returned</b>.</p><p>Note that scaling affects all of the character widths, interletter spacing, and interword spacing. It is inadvisable to stretch or compress text by a large amount, as it will quickly make the text unreadable. If your objective is to justify text, you will usually be better off using &quot;charspace&quot; and &quot;wordspace&quot; to expand (or slightly condense) a line to fill a desired width. Also see the text_justify() calls for this purpose.</p> <p>leading</p>

<pre>    $leading = $content-&gt;leading($leading)
    $leading = $content-&gt;leading()
</pre>

<p>Sets the text leading, which is the distance between baselines. This is initially <b>zero</b> (i.e., the lines will be printed on top of each other). The unit of leading is points. If $leading is given, the current setting is replaced by that value and $self is <b>returned</b> (to permit chaining). If $leading is not given, the current setting is <b>returned</b>.</p><p>Note that &quot;leading&quot; here is defined as used in electronic typesetting and the PDF specification, which is the full interline spacing (text baseline to text baseline distance, in points). In cold metal typesetting, <i>leading</i> was usually the <i>extra</i> spacing between lines beyond the font height itself, created by inserting lead (type alloy) shims.</p> <p>render</p>

<pre>    $mode = $content-&gt;render($mode)
</pre>

<p>Sets the text rendering mode.</p><dl> 
<dt>0 = Fill text</dt> 
 
<dt>1 = Stroke text (outline)</dt> 
 
<dt>2 = Fill, then stroke text</dt> 
 
<dt>3 = Neither fill nor stroke text (invisible)</dt> 
 
<dt>4 = Fill text and add to path for clipping</dt> 
 
<dt>5 = Stroke text and add to path for clipping</dt> 
 
<dt>6 = Fill, then stroke text and add to path for clipping</dt> 
 
<dt>7 = Add text to path for clipping</dt> 

</dl> <p>If $mode is given, the current setting is replaced by that value and $self is <b>returned</b> (to permit chaining). If $mode is not given, the current setting is <b>returned</b>.</p> <p>rise</p>

<pre>    $dist = $content-&gt;rise($dist)
</pre>

<p>Adjusts the baseline up or down from its current location. This is initially zero. A $dist greater than 0 moves the baseline <b>up</b> the page (y increases).</p><p>Use this for creating superscripts or subscripts (usually along with an adjustment to the font size). If $dist is given, the current setting is replaced by that value and $self is <b>returned</b> (to permit chaining). If $dist is not given, the current setting is <b>returned</b>.</p> <p>textstate</p>

<pre>    %state = $content-&gt;textstate('charspace'=&gt;$value, 'wordspace'=&gt;$value, ...)
</pre>

<p>This is a shortcut for setting multiple text state parameters at once. If any parameters are set, an <i>empty</i> hash is <b>returned</b>. This can also be used without arguments to retrieve the current text state settings (a hash of the state is <b>returned</b>).</p><p><b>Note:</b> This does not work with the &quot;save&quot; and &quot;restore&quot; commands.</p> <p>font</p>

<pre>    $content-&gt;font($font_object, $size)  # Set
    ($font_object, $size) = $content-&gt;font()  # Get
</pre>

<p>Sets or gets the font and font size. $font is an object created by calling &quot;font&quot; in PDF::Builder to add the font to the document.</p>
<pre>    # Example (12 point Helvetica)
    my $pdf = PDF::Builder-&gt;new();
    my $font = $pdf-&gt;font('Helvetica');
    $text-&gt;font($font, 24);
    $text-&gt;position(72, 720);
    $text-&gt;text('Hello, World!');
    $pdf-&gt;save('sample.pdf');
</pre>
<p>Or, get the current font object and size setting:</p>

<pre>    my ($font, $size) = $text-&gt;font();
</pre>
<p>Results ($font and $size) are indeterminate if <b>font()</b> was not previously called using them.</p> <p><i>Positioning Text</i></p>
<p>position</p>

<pre>    $content = $content-&gt;position($x, $y) # Set (also returns object, for ease of chaining)
    ($x, $y) = $content-&gt;position()  # Get
</pre>

<p>If called <i>with</i> arguments (Set), moves to the start of the current line of text, offset by $x and $y (right and up for positive values).</p><p>If called <i>without</i> arguments (Get), returns the current position of the cursor (before the effects of any coordinate transformation methods).</p>
<p>Note that this is very similar in function to distance(), added recently to PDF::API2 and added here for compatibility.</p> <p>textpos, (see also) position</p>

<pre>    ($tx,$ty) = $content-&gt;textpos()
</pre>

<p><b>Returns</b> the current text position on the page (where next write will happen) as an array.</p><p><b>Note:</b> This does not affect the PDF in any way. It only tells you where the the next write will occur.</p>
<p><b>Alternate name:</b> &quot;position&quot; (added for compatibility with PDF::API2)</p> <p>distance</p>

<pre>    $content-&gt;distance($dx,$dy)
</pre>

<p>This moves to the start of the previously-written line, plus an offset by the given amounts, which are both required. &quot;[0,0]&quot; would overwrite the previous line, while &quot;[0,36]&quot; would place the new line 36pt <i>above</i> the old line (higher y). The $dx moves to the right, if positive.</p><p>&quot;distance&quot; is analogous to graphic's &quot;move&quot;, except that it is relative to the beginning of the previous text write, not to the coordinate origin. <b>Note</b> that subsequent text writes will be relative to this new starting (left) point and Y position! E.g., if you give a non-zero $dx, subsequent lines will be indented by that amount.</p> <p>cr</p>

<pre>    $content-&gt;cr()
    $content-&gt;cr($vertical_offset)
    $content-&gt;cr(0)
</pre>

<p>If passed without an argument, moves (down) to the start of the <i>next</i> line (distance set by &quot;leading&quot;). This is similar to nl().</p><p>If passed <i>with</i> an argument, the &quot;leading&quot; distance is ignored and the next line starts that far <i>up</i> the page (positive value) or <i>down</i> the page (negative value) from the current line. &quot;Y&quot; increases upward, so a negative value would normally be used to get to the next line down.</p>
<p>An argument of <i>0</i> would simply return to the start of the present line, overprinting it with new text. That is, it acts as a simple carriage return, without a linefeed.</p>
<p>Note that any setting for &quot;leading&quot; is ignored. If you wish to account for the &quot;leading&quot; setting, you may wish to use the &quot;crlf&quot; method instead.</p> <p>nl</p>

<pre>    $content-&gt;nl()
    $content-&gt;nl($indent)
    $content-&gt;nl(0)
</pre>

<p>Moves to the start of the next line (see &quot;leading&quot;). If $indent is not given, or is 0, there is no indentation. Otherwise, indent by that amount (<i>out</i>dent if a negative value). The unit of measure is hundredths of a &quot;unit of text space&quot;, or roughly 88 per em.</p><p>Note that any setting for &quot;leading&quot; is ignored. If you wish to account for the &quot;leading&quot; setting, you may wish to use the &quot;crlf&quot; method instead.</p> <p>crlf</p>

<pre>    $content = $content-&gt;crlf()
</pre>

<p>Moves to the start of the next line, based on the &quot;leading&quot; setting. It returns its own object, for ease of chaining.</p><p>If leading isn't set, a default distance of 120% of the font size will be used.</p>
<p>Added for compatibility with PDF::API2 changes; may be used to replace both &quot;cr&quot; and &quot;nl&quot; methods.</p> <p>advancewidth, text_width</p>

<pre>    $width = $content-&gt;advancewidth($string, %opts)
</pre>

<p>Returns the number of points that will be used (horizontally) by the input string. This assumes all on one line (no line breaking).</p><p>Options %opts:</p>
<dl> 
<dt>'font' =&gt; $f3_TimesRoman</dt> 
<dd>Change the font used, overriding $self-&gt;{' font'}. The font must have been previously created (i.e., is not the name). Example: use Times-Roman.</dd> 
<dt>'fontsize' =&gt; 12</dt> 
<dd>Change the font size, overriding $self-&gt;{' fontsize'}. Example: 12 pt font.</dd> 
<dt>'wordspace' =&gt; 0.8</dt> 
<dd>Change the additional word spacing, overriding $self-&gt;<b>wordspace()</b>. Example: add 0.8 pt between words.</dd> 
<dt>'charspace' =&gt; -2.1</dt> 
<dd>Change the additional character spacing, overriding $self-&gt;<b>charspace()</b>. Example: subtract 2.1 pt between letters, to condense the text.</dd> 
<dt>'hscale' =&gt; 125</dt> 
<dd>Change the horizontal scaling factor, overriding $self-&gt;<b>hscale()</b>. Example: stretch text to 125% of its natural width.</dd>
</dl> <p><b>Returns</b> the <b>width of the </b><b>$string</b> (when set as a line of type), based on all currently set text-state attributes. These can optionally be overridden with %opts. <i>Note that these</i> <i>values temporarily </i><b><i>replace</i></b><i> the existing values, </i><b><i>not</i></b><i> scaling them up or</i> <i>down.</i> For example, if the existing charspace is 2, and you give in options a value of 3, the value used is 3, not 5.</p>
<p><b>Note:</b> This does not affect the PDF in any way. It only tells you how much horizontal space a text string will take up.</p>
<p><b>Alternate name:</b> &quot;text_width&quot;</p>
<p>This is provided for compatibility with PDF::API2.</p> <p><i>Rendering Text</i></p>
<p>Single Lines</p>
<p>text</p>

<pre>    $width = $content-&gt;text($text, %opts)
</pre>

<p>Adds text to the page (left justified by default). The width used (in points) is <b>returned</b>.</p><p>Options:</p>
<dl> 
<dt>'align' =&gt; position</dt> 
<dd>Align the text, assuming left-to-right writing direction (RTL/bidirectional is not currently supported).</dd>
</dl> <dl> 
<dt>'l' or 'left' (case insensitive).</dt> 
<dd><b>default.</b> Text <i>begins</i> at the current text position.</dd> 
<dt>'c' or 'center' (case insensitive).</dt> 
<dd>Text is <i>centered</i> at the current text position.</dd> 
<dt>'r' or 'right' (case insensitive).</dt> 
<dd>Text <i>ends</i> (is right justified to) at the current text position.</dd>
</dl> <p>In all cases, the ending text position is at the (right) end of the text. If mixing various alignments, you should explicitly place the current text position so as to not overwrite earlier text.</p> <dl> 
<dt>'indent' =&gt; $distance</dt> 
<dd>Indents the text by the number of points (A value less than 0 gives an <i>outdent</i>). The indentation amount moves the text left (negative indentation) or right (positive indentation), regardless of alignment. This allows desired alignment effects (for centered and right) that aren't exactly aligned on the current position. For example, consider a column of decimal numbers centered on a desired <i>x</i> position, but aligned on their decimal points. The &quot;indent&quot; would be on a per-line basis, adjusted by the length of the number and the decimal position.</dd> 
<dt>'underline' =&gt; 'none'</dt> 
 
<dt>'underline' =&gt; 'auto'</dt> 
 
<dt>'underline' =&gt; $distance</dt> 
 
<dt>'underline' =&gt; [$distance, $thickness, ...]</dt> 
<dd>Underlines the text. $distance is the number of units beneath the baseline, and $thickness is the width of the line. Multiple underlines can be made by passing several distances and thicknesses. A value of 'none' means no underlining (is the default). <p>Example:</p>  <pre>    # 3 underlines:
    #   distance 4, thickness 1, color red
    #   distance 7, thickness 1.5, color yellow
    #   distance 11, thickness 2, color (strokecolor default)
    'underline' =&gt; [4,[1,'red'],7,[1.5,'yellow'],11,2],
    </pre> </dd> 
<dt>'strikethru' =&gt; 'none'</dt> 
 
<dt>'strikethru' =&gt; 'auto'</dt> 
 
<dt>'strikethru' =&gt; $distance</dt> 
 
<dt>'strikethru' =&gt; [$distance, $thickness, ...]</dt> 
<dd>Strikes through the text (like HTML <i>s</i> tag). A value of 'auto' places the line about 30% of the font size above the baseline, or a specified $distance (above the baseline) and $thickness (in points). Multiple strikethroughs can be made by passing several distances and thicknesses. A value of 'none' means no strikethrough. It is the default. <p>Example:</p>  <pre>    # 2 strikethroughs:
    #   distance 4, thickness 1, color red
    #   distance 7, thickness 1.5, color yellow
    'strikethru' =&gt; [4,[1,'red'],7,[1.5,'yellow']],
    </pre> </dd> 
<dt>'strokecolor' =&gt; color_spec</dt> 
<dd>Defines the underline or strikethru line color, if different from the text color.</dd>
</dl> 
<p>textHS</p>

<pre>    $width = $content-&gt;textHS($HSarray, $settings, %opts)
</pre>

<p>Takes an array of hashes produced by HarfBuzz::Shaper and outputs them to the PDF output file. HarfBuzz outputs glyph CIDs and positioning information. It may rearrange and swap characters (glyphs), and the result may bear no resemblance to the original Unicode point list. You should see examples/HarfBuzz.pl, which shows a number of examples with Latin and non-Latin text, as well as vertical writing. https://www.catskilltech.com/Examples has a sample available in case you want to see some examples of what HarfBuzz can do, and don't yet have HarfBuzz::Shaper installed.</p><dl> 
<dt>$HSarray</dt> 
<dd>This is the reference to array of hashes produced by HarfBuzz::Shaper, normally unchanged after being created (but <i>can</i> be modified). See &quot;Using Shaper&quot; in PDF::Builder::Docs for some things that can be done.</dd> 
<dt>$settings</dt> 
<dd>This a reference to a hash of various pieces of information that textHS() needs in order to function. They include:</dd>
</dl> <dl> 
<dt>'script' =&gt; 'script_name'</dt> 
<dd>This is the standard 4 letter code (e.g., 'Latn') for the script (alphabet and writing system) you're using. Currently, only Latn (Western writing systems) do kerning, and 'Latn' is the default. HarfBuzz::Shaper will usually be able to figure out from the Unicode points used what the script is, and you might be able to use the set_script() call to override its guess. However, PDF::Builder and HarfBuzz::Shaper do not talk to each other about the script being used.</dd> 
<dt>'features' =&gt; array_of_features</dt> 
<dd>This item is <b>required</b>, but may be empty, e.g., &quot;$settings-&gt;{'features'} = ();&quot;. It can include switches using the standard HarfBuzz naming, and a + or - switch, such as '-liga' to turn <b>off</b> ligatures. '-liga' and '-kern', to turn off ligatures and kerning, are the only features supported currently. <b>Note</b> that this is separate from any switches for features that you send to HarfBuzz::Shaper (with &quot;$hb-&gt;add_features()&quot;, etc.) when you run it (before textHS()).</dd> 
<dt>'language' =&gt; 'language_code'</dt> 
<dd>This item is optional and currently does not appear to have any substantial effect with HarfBuzz::Shaper. It is the standard code for the language to be used, such as 'en' or 'en_US'. You might need to define this for HarfBuzz::Shaper, in case that system can't surmise the language rules to be used.</dd> 
<dt>'dir' =&gt; 'flag'</dt> 
<dd>Tell textHS() whether this text is to be written in a Left-To-Right manner (<b>L</b>, the <b>default</b>), Right-To-Left (<b>R</b>), Top-To-Bottom (<b>T</b>), or Bottom-To-Top (<b>B</b>). From the script used (Unicode points), HarfBuzz::Shaper can usually figure out what direction to write text in. Also, HarfBuzz::Shaper does not share its information with PDF::Builder -- you need to separately specify the direction, unless you want to accept the default LTR direction. You <i>can</i> use HarfBuzz::Shaper's get_direction() call (in addition to get_language() and get_script()) to see what HarfBuzz thinks is the correct text direction. set_direction() may be used to override Shaper's guess as to the direction. <p>By the way, if the direction is RTL, HarfBuzz will reverse the text and return an array with the last character first (to be written LTR). Likewise, for BTT, HarfBuzz will reverse the text and return a string to be written from the top down. Languages which are normally written horizontally are usually set vertically with direction TTB. If setting text vertically, ligatures and kerning, as well as character connectivity for cursive scripts, are automatically turned off, so don't let the direction default to LTR or RTL in the Shaper call, and then try to fix it up in textHS().</p> </dd> 
<dt>align =&gt; 'flag'</dt> 
<dd>Given the current output location, align the text at the <b>B</b>eginning of the line (left for LTR, right for RTL), <b>C</b>entered at the location, or at the <b>E</b>nd of the line (right for LTR, left for RTL). The default is <b>B</b>. <b>C</b>entered is analogous to using text_center(), and <b>E</b>nd is analogous to using text_right(). Similar alignments are done for TTB and BTT.</dd> 
<dt>'dump' =&gt; flag</dt> 
<dd>Set to 1, it prints out positioning and glyph CID information (to STDOUT) for each glyph in the chunk. The default is 0 (no information dump).</dd> 
<dt>'minKern' =&gt; amount (default 1)</dt> 
<dd>If the amount of kerning (font character width <b>differs from</b> glyph <i>ax</i> value) is <i>larger</i> than this many character grid units, use the unaltered ax for the width (textHS() will output a kern amount in the TJ operation). Otherwise, ignore kerning and use ax of the actual character width. The intent is to avoid bloating the PDF code with unnecessary tiny kerning adjustments in the TJ operation.</dd>
</dl> 
<dl> 
<dt>%opts</dt> 
<dd>This a hash of options.</dd>
</dl> <dl> 
<dt>'underline' =&gt; underlining_instructions</dt> 
<dd>See text() for available instructions.</dd> 
<dt>'strikethru' =&gt; strikethrough_instructions</dt> 
<dd>See text() for available instructions.</dd> 
<dt>'strokecolor' =&gt; line_color</dt> 
<dd>Color specification (e.g., 'green', '#FF3377') for underline or strikethrough, if not given in an array with their instructions.</dd>
</dl>  <p>Text is sent <i>separately</i> to HarfBuzz::Shaper in 'chunks' ('segments') of a single script (alphabet), a single direction (LTR, RTL, TTB, or BTT), a single font file, and a single font size. A chunk may consist of a large amount of text, but at present, textHS() can only output a single line. For long lines that need to be split into column-width lines, the best way may be to take the array of hashes returned by HarfBuzz::Shaper and split it into smaller chunks at spaces and other whitespace. You may have to query the font to see what the glyph CIDs are for space and anything else used.</p>
<p>It is expected that when textHS() is called, that the font and font size have already been set in PDF::Builder code, as this information is needed to interpret what HarfBuzz::Shaper is returning, and to write it to the PDF file. Needless to say, the font should be opened from the same file as was given to HarfBuzz::Shaper (ttfont() only, with .ttf or .otf files), and the font size must be the same. The appropriate location on the page must also already have been specified.</p> <p>advancewidthHS, text_widthHS</p>

<pre>    $width = $content-&gt;advancewidthHS($HSarray, $settings, %opts)
</pre>

<p>Returns text chunk width (in points) for Shaper-defined glyph array. This is the horizontal width for LTR and RTL direction, and the vertical height for TTB and BTT direction. <b>Note:</b> You must define the font and font size <i>before</i> calling advancewidthHS().</p><dl> 
<dt>$HSarray</dt> 
<dd>The array reference of glyphs created by the HarfBuzz::Shaper call. See textHS() for details.</dd> 
<dt>$settings</dt> 
<dd>the hash reference of settings. See textHS() for details.</dd>
</dl> <dl> 
<dt>'dir' =&gt; 'L' etc.</dt> 
<dd>the direction of the text, to know which &quot;advance&quot; value to sum up.</dd>
</dl> 
<dl> 
<dt>%opts</dt> 
<dd>Options. Unlike advancewidth(), you cannot override the font, font size, etc. used by HarfBuzz::Shaper to calculate the glyph list.</dd>
</dl> <dl> 
<dt>'doKern' =&gt; flag (default 1)</dt> 
<dd>If 1, cancel minor kerns per &quot;minKern&quot; setting. This flag should be 0 (false) if <b>-kern</b> was passed to HarfBuzz::Shaper (do not kern text). This is treated as 0 if an ax override setting is given.</dd> 
<dt>'minKern' =&gt; amount (default 1)</dt> 
<dd>If the amount of kerning (font character width <b>differs from</b> glyph <i>ax</i> value) is <i>larger</i> than this many character grid units, use the unaltered <i>ax</i> for the width (textHS() will output a kern amount in the TJ operation). Otherwise, ignore kerning and use ax of the actual character width. The intent is to avoid bloating the PDF code with unnecessary tiny kerning adjustments in the TJ operation.</dd>
</dl>  <p>Returns total width in points.</p>
<p><b>Alternate name:</b> &quot;text_widthHS&quot;</p> <h3>Advanced Methods</h3>
<p><i>save</i></p>

<pre>    $content-&gt;save()
</pre>

<p>Saves the current <i>graphics</i> state on a PDF stack. See PDF definition 8.4.2 through 8.4.4 for details. This includes the line width, the line cap style, line join style, miter limit, line dash pattern, stroke color, fill color, current transformation matrix, current clipping port, flatness, and dictname.</p><p>This method applies to <i>only</i> <i>gfx/graphics</i> objects. If attempted with <i>text</i> objects, you will receive a one-time (per run) warning message, and should update your code <b>not</b> to do <b>save()</b> and <b>restore()</b> on a text object. Only <b>save()</b> generates the message, as presumably each <b>restore()</b> has already had a <b>save()</b> performed.</p> <p><i>restore</i></p>

<pre>    $content-&gt;restore()
</pre>

<p>Restores the most recently saved graphics state (see &quot;save&quot;), removing it from the stack. You cannot <i>restore</i> the graphics state (pop it off the stack) unless you have done at least one <i>save</i> (pushed it on the stack). This method applies to both <i>text</i> and <i>gfx/graphics</i> objects.</p>
<p><i>add</i></p>

<pre>    $content-&gt;add(@content)
</pre>

<p>Add raw content (arbitrary string(s)) to the PDF stream. You will generally want to use the other methods in this class instead, unless this is in order to implement some PDF operation that PDF::Builder does not natively support. An array of multiple strings may be given; they will be concatenated with spaces between them.</p><p>Be careful when doing this, as you are dabbling in the black arts, directly setting PDF operations!</p>
<p>One interesting use is to split up an overly long object stream that is giving your editor problems when exploring a PDF file. Add a newline <b>add(&quot;\n&quot;)</b> every few hundred bytes of output or so, to do this. Note that you must use double quotes (quotation marks), rather than single quotes (apostrophes).</p>
<p>Use extreme care if inserting <b>BT</b> and <b>ET</b> markers into the PDF stream. You may want to use textstart() and textend() calls instead, and even then, there are many side effects either way. It is generally not useful to suspend text mode with ET/<b>textend()</b> and BT/<b>textstart()</b>, but it is possible, if you <i>really</i> need to do it.</p>
<p>Another, useful, case is when your input PDF is from the <b>Chrome browser</b> printing a page to PDF with headers and/or footers. In some versions, this leaves the PDF page with a strange scaling (such as the page height in points divided by 3300) and the Y-axis flipped so 0 is at the top. This causes problems when trying to add additional text or graphics in a new text or graphics record, where text is flipped (mirrored) upside down and at the wrong end of the page. If this happens, you might be able to cure it by adding</p>

<pre>    $scale = .23999999; # example, 792/3300, examine PDF or experiment!
     ...
    if ($scale != 1) {
        my @pageDim = $page-&gt;mediabox();     # e.g., 0 0 612 792
        my $size_page = $pageDim[3]/$scale;  # 3300 = 792/.23999999
        my $invScale = 1.0/$scale;           # 4.16666684
        $text-&gt;add(&quot;$invScale 0 0 -$invScale 0 $size_page cm&quot;);
    }
</pre>
<p>as the first output to the $text stream. Unfortunately, it is difficult to predict exactly what $scale should be, as it may be 3300 units per page, or a fixed amount. You may need to examine an uncompressed PDF file stream to see what is being used. It <i>might</i> be possible to get the input (original) PDF into a string and look for a certain pattern of &quot;cm&quot; output</p>

<pre>    .2399999 0 0 -.23999999 0 792 cm
</pre>
<p>or similar, which is not within a save/restore (q/Q). If the stream is already compressed, this might not be possible.</p> <p><i>addNS</i></p>

<pre>    $content-&gt;addNS(@content)
</pre>

<p>Like add(), but does <b>not</b> make sure there is a space between each element and before and after the new content. It is up to <i>you</i> to ensure that any necessary spaces in the PDF stream are placed there explicitly!</p>
<p><i>compressFlate</i></p>

<pre>    $content-&gt;compressFlate()
</pre>

<p>Marks content for compression on output. This is done automatically in nearly all cases, so you shouldn't need to call this yourself.</p><p>The new() call can set the <b>compress</b> parameter to 'flate' (default) to compress all object streams, or 'none' to suppress compression and allow you to examine the output in an editor.</p> <p><i>textstart</i></p>

<pre>    $content-&gt;textstart()
</pre>

<p>Starts a text object (ignored if already in a text object). You will likely want to use the text() method (text <i>context</i>, not text output) instead.</p><p>Note that calling this method, besides outputting a <b>BT</b> marker, will reset most text settings to their default values. In addition, <b>BT</b> itself will reset some transformation matrices.</p> <p><i>textend</i></p>

<pre>    $content-&gt;textend()
</pre>

<p>Ends a text object (ignored if not in a text object).</p><p>Note that calling this method, besides outputting an <b>ET</b> marker, will output any accumulated <i>poststream</i> content.</p>
