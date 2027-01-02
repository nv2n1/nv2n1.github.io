---
title: "PDF::Builder::Lite(3)"
name: "pdf-builder-lite"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-lite/"
description: "PDF::Builder::Lite – Lightweight PDF creation methods (UNMAINTAINED)"
---

<p>PDF::Builder::Lite – Lightweight PDF creation methods (UNMAINTAINED)</p> <h2>SYNOPSIS</h2>
<pre><code>    $pdf = PDF::Builder::Lite-&gt;new();
    $pdf-&gt;page(595,842);
    $img = $pdf-&gt;image('some.jpg');
    $font = $pdf-&gt;corefont('Times-Roman');
    $font = $pdf-&gt;ttfont('TimesNewRoman.ttf');</code></pre><h2>DESCRIPTION</h2>
<p>=======================================================================</p>
<p>This class is unmaintained (since 2007) and should not be used in new code. It combines many of the methods from PDF::Builder and PDF::Builder::Content into a single class but isn't really otherwise any easier to use.</p>
<p>There have been many improvements and clarifications made to the rest of the distribution that aren't reflected here, so the term &quot;Lite&quot; no longer applies. It remains solely for compatibility with existing legacy code.</p>
<p><b>As it is unmaintained, we </b><b><i>strongly</i></b><b> suggest that you not use &quot;Lite&quot;. If</b> <b>you have old applications that make use of it, we suggest that you consider</b> <b>upgrading them to use current, supported, PDF::Builder facilities. Although</b> <b>we try to maintain backwards compatibility for calls made by &quot;Lite&quot;, there is</b> <b>no guarantee that something may break when called by &quot;Lite&quot;!</b></p>
<p>=======================================================================</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $pdf = PDF::Builder::Lite-&gt;new(%opts)
    $pdf = PDF::Builder::Lite-&gt;new()
</pre> <h3>page</h3>
<pre>    $pdf-&gt;page()
    $pdf-&gt;page($width,$height)
    $pdf-&gt;page($llx,$lly, $urx,$ury)
</pre>

<p>Opens a new page.</p> <h3>mediabox</h3>
<pre>    $pdf-&gt;mediabox($w,$h)
    $pdf-&gt;mediabox($llx,$lly, $urx,$ury)
</pre>

<p>Sets the global mediabox.</p> <h3>saveas</h3>
<pre>    $pdf-&gt;saveas($file)
</pre>

<p>Saves the document (may <b>not</b> be modified later) and deallocates the PDF structures.</p><p>If $file is just a hyphen '-', the stringified copy is returned, otherwise the file is saved, and $self is returned (for chaining calls).</p> <h3>corefont</h3>
<pre>    $font = $pdf-&gt;corefont($fontname)
</pre>

<p>Returns a new or existing Adobe core font object.</p><p><b>Examples:</b></p>

<pre>    $font = $pdf-&gt;corefont('Times-Roman');
    $font = $pdf-&gt;corefont('Times-Bold');
    $font = $pdf-&gt;corefont('Helvetica');
    $font = $pdf-&gt;corefont('ZapfDingbats');
</pre> <h3>ttfont</h3>
<pre>    $font = $pdf-&gt;ttfont($ttfile)
</pre>

<p>Returns a new or existing TrueType font object.</p><p><b>Examples:</b></p>

<pre>    $font = $pdf-&gt;ttfont('TimesNewRoman.ttf');
    $font = $pdf-&gt;ttfont('/fonts/Univers-Bold.ttf');
    $font = $pdf-&gt;ttfont('../Democratica-SmallCaps.ttf');
</pre> <h3>psfont</h3>
<pre>    $font = $pdf-&gt;psfont($ps_file, %options)
    $font = $pdf-&gt;psfont($ps_file)
</pre>

<p>Returns a new Type1 (PS) font object.</p><p><b>Examples:</b></p>

<pre>    $font = $pdf-&gt;psfont('TimesRoman.pfa', 'afmfile' =&gt; 'TimesRoman.afm', 'encode' =&gt; 'latin1');
    $font = $pdf-&gt;psfont('/fonts/Univers.pfb', 'pfmfile' =&gt; '/fonts/Univers.pfm', 'encode' =&gt; 'latin2');
</pre> <h3>create_egs</h3>
<pre>    $egs = $pdf-&gt;create_egs()
</pre>

<p>Returns a new extended-graphics-state object.</p><p><b>Examples:</b></p>

<pre>    $egs = $pdf-&gt;create_egs();
</pre> <h3>image_jpeg</h3>
<pre>    $img = $pdf-&gt;image_jpeg($file)
</pre>

<p>Returns a new JPEG image object.</p> <h3>image_png</h3>
<pre>    $img = $pdf-&gt;image_png($file)
</pre>

<p>Returns a new PNG image object.</p> <h3>image_tiff</h3>
<pre>    $img = $pdf-&gt;image_tiff($file, %opts)
    $img = $pdf-&gt;image_tiff($file)
</pre>

<p>Returns a new TIFF image object.</p> <h3>image_pnm</h3>
<pre>    $img = $pdf-&gt;image_pnm($file)
</pre>

<p>Returns a new PNM image object.</p> <h3>savestate</h3>
<pre>    $pdf-&gt;savestate()
</pre>

<p>Saves the state of the page.</p> <h3>restorestate</h3>
<pre>    $pdf-&gt;restorestate()
</pre>

<p>Restores the state of the page.</p> <h3>egstate</h3>
<pre>    $pdf-&gt;egstate($egs)
</pre>

<p>Sets extended-graphics state.</p> <h3>fillcolor</h3>
<pre>    $pdf-&gt;fillcolor($color)
</pre>

<p>Sets the fill color. See &quot;strokecolor&quot; for color names and specifications.</p> <h3>strokecolor</h3>
<pre>    $pdf-&gt;strokecolor($color)
</pre>

<p>Sets the stroke color.</p><p><b>Defined color-names are:</b></p>

<pre>    aliceblue, antiquewhite, aqua, aquamarine, azure, beige, bisque, black, blanchedalmond,
    blue, blueviolet, brown, burlywood, cadetblue, chartreuse, chocolate, coral, cornflowerblue,
    cornsilk, crimson, cyan, darkblue, darkcyan, darkgoldenrod, darkgray, darkgreen, darkgrey,
    darkkhaki, darkmagenta, darkolivegreen, darkorange, darkorchid, darkred, darksalmon,
    darkseagreen, darkslateblue, darkslategray, darkslategrey, darkturquoise, darkviolet,
    deeppink, deepskyblue, dimgray, dimgrey, dodgerblue, firebrick, floralwhite, forestgreen,
    fuchsia, gainsboro, ghostwhite, gold, goldenrod, gray, grey, green, greenyellow, honeydew,
    hotpink, indianred, indigo, ivory, khaki, lavender, lavenderblush, lawngreen, lemonchiffon,
    lightblue, lightcoral, lightcyan, lightgoldenrodyellow, lightgray, lightgreen, lightgrey,
    lightpink, lightsalmon, lightseagreen, lightskyblue, lightslategray, lightslategrey,
    lightsteelblue, lightyellow, lime, limegreen, linen, magenta, maroon, mediumaquamarine,
    mediumblue, mediumorchid, mediumpurple, mediumseagreen, mediumslateblue, mediumspringgreen,
    mediumturquoise, mediumvioletred, midnightblue, mintcream, mistyrose, moccasin, navajowhite,
    navy, oldlace, olive, olivedrab, orange, orangered, orchid, palegoldenrod, palegreen,
    paleturquoise, palevioletred, papayawhip, peachpuff, peru, pink, plum, powderblue, purple,
    red, rosybrown, royalblue, saddlebrown, salmon, sandybrown, seagreen, seashell, sienna,
    silver, skyblue, slateblue, slategray, slategrey, snow, springgreen, steelblue, tan, teal,
    thistle, tomato, turquoise, violet, wheat, white, whitesmoke, yellow, yellowgreen
</pre>
<p>or the rgb-hex-notation:</p>

<pre>    #rgb, #rrggbb, #rrrgggbbb and #rrrrggggbbbb
</pre>
<p>or the cmyk-hex-notation:</p>

<pre>    %cmyk, %ccmmyykk, %cccmmmyyykkk and %ccccmmmmyyyykkkk
</pre>
<p>or the hsl-hex-notation:</p>

<pre>    &amp;hsl, &amp;hhssll, &amp;hhhssslll and &amp;hhhhssssllll
</pre>
<p>or the hsv-hex-notation:</p>

<pre>    !hsv, !hhssvv, !hhhsssvvv and !hhhhssssvvvv
</pre> <h3>linedash</h3>
<pre>    $pdf-&gt;linedash(@dash)
</pre>

<p>Sets the line dash pattern.</p> <h3>linewidth</h3>
<pre>    $pdf-&gt;linewidth($width)
</pre>

<p>Sets the line width.</p> <h3>transform</h3>
<pre>    $pdf-&gt;transform(%opts)
</pre>

<p>Sets transformations (i.e., translate, rotate, scale, skew) in PDF-canonical order.</p><p><b>Example:</b></p>

<pre>    $pdf-&gt;transform(
        'translate' =&gt; [$x,$y],
        'rotate'    =&gt; $rot,
        'scale'     =&gt; [$sx,$sy],
        'skew'      =&gt; [$sa,$sb],
    )
</pre> <h3>move</h3>
<pre>    $pdf-&gt;move($x,$y)
</pre>

<p>Move to a new drawing location at C[$x,$y].</p> <h3>line</h3>
<pre>    $pdf-&gt;line($x,$y)
</pre>

<p>Draw a line to C[$x,$y].</p> <h3>curve</h3>
<pre>    $pdf-&gt;curve($x1,$y1, $x2,$y2, $x3,$y3)
</pre>

<p>Draw a Bezier curve with three control points.</p> <h3>arc</h3>
<pre>    $pdf-&gt;arc($xc,$yc, $rx,$ry, $alpha,$beta, $move, $dir)
    $pdf-&gt;arc($xc,$yc, $rx,$ry, $alpha,$beta, $move)
</pre>

<p>Draw an arc centered at C[$xc,$yc], with x radius C[$rx] and y radius C[$ry], from C[$alpha] degrees to C[$beta] degrees. If C[$move] is <i>true</i>, do <b>not</b> draw a line to the start of the arc. C[$dir] defaults to 0 for counter-clockwise sweep, and may be set to 1 for a clockwise sweep.</p> <h3>ellipse</h3>
<pre>    $pdf-&gt;ellipse($xc,$yc, $rx,$ry)
</pre>

<p>Draw an ellipse centered at C[$xc,$yc], with x radius C[$rx] and y radius C[$ry].</p> <h3>circle</h3>
<pre>    $pdf-&gt;circle($xc,$yc, $r)
</pre>

<p>Draw a circle centered at C[$xc,$yc], of radius C[$r].</p> <h3>rect</h3>
<pre>    $pdf-&gt;rect($x,$y, $w,$h)
</pre>

<p>Draw a rectangle with lower left corner at C[$x,$y], width (+x) C[$w] and height (+y) C[$h].</p> <h3>rectxy</h3>
<pre>    $pdf-&gt;rectxy($x1,$y1, $x2,$y2)
</pre>

<p>Draw a rectangle with opposite corners C[$x1,$y1] and C[$x2,$y2].</p> <h3>poly</h3>
<pre>    $pdf-&gt;poly($x1,$y1, ..., $xn,$yn)
</pre>

<p>Draw a polyline (multiple line segments) starting at (<i>move</i> to) C[$x1,$y1] and continuing on to C[$x2,$y2], ..., C[$xn,$yn].</p> <h3>close</h3>
<pre>    $pdf-&gt;close()
</pre>

<p>Close a shape (draw a line back to the beginning).</p> <h3>stroke</h3>
<pre>    $pdf-&gt;stroke()
</pre>

<p>Stroke (actually draw) a shape whose path has already been laid out, using the requested &quot;strokecolor&quot;.</p> <h3>fill</h3>
<pre>    $pdf-&gt;fill()
</pre>

<p>Fill in a closed geometry (path), using the requested &quot;fillcolor&quot;. The <i>non-zero winding rule</i> is used if the path crosses itself.</p> <h3>fillstroke</h3>
<pre>    $pdf-&gt;fillstroke()
</pre>

<p>Fill (using &quot;fillcolor&quot;) <i>and</i> stroke (using &quot;strokecolor&quot;) a closed path. The <i>non-zero winding rule</i> is used if the path crosses itself.</p> <h3>image</h3>
<pre>    $pdf-&gt;image($imgobj, $x,$y, $w,$h)
    $pdf-&gt;image($imgobj, $x,$y, $scale)
    $pdf-&gt;image($imgobj, $x,$y)
</pre>

<p><b>Please Note:</b> The width/height or scale given is in user-space coordinates, which are subject to transformations which may have been specified beforehand.</p><p>Per default this has a 72dpi resolution, so if you want an image to have a 150 or 300dpi resolution, you should specify a scale of 72/150 (or 72/300) or adjust width/height accordingly.</p> <h3>textstart</h3>
<pre>    $pdf-&gt;textstart()
</pre>

<p>Forces the start of text mode while in graphics.</p> <h3>textfont</h3>
<pre>    $pdf-&gt;textfont($fontobj, $size)
</pre>

<p>Define the current font to be an (already defined) font object at the given size.</p> <h3>textleading</h3>
<pre>    $txt-&gt;textleading($leading)
</pre>

<p>Set the baseline-to-baseline &quot;leading&quot; to be used for text lines.</p> <h3>text</h3>
<pre>    $pdf-&gt;text($string)
</pre>

<p>Applies (writes out) the given text at the current text location, using the already-specified font.</p> <h3>nl</h3>
<pre>    $pdf-&gt;nl()
</pre>

<p>Write a newline (drop down to the next line).</p> <h3>textend</h3>
<pre>    $pdf-&gt;textend()
</pre>

<p>Force an end to text output and return to graphics.</p> <h3>print</h3>
<pre>    $pdf-&gt;print($font, $size, $x,$y, $rot, $just, $text)
</pre>

<p>Convenience wrapper for shortening the textstart..textend sequence.</p><p>Go into text mode, set the font to the object and size, go to the location, set any rotation, set justification, and write the array of text. Justification is 0 for left, 1 for center, and 2 for right.</p> <h2>AUTHOR</h2>
<p>This module was originally written by Alfred Reibenschuh. It has had some minor updates over time, but otherwise is mostly unchanged.</p>
