---
title: "PDF::API2::Lite(3)"
name: "pdf-api2-lite"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-lite/"
description: "PDF::API2::Lite – (do not use)"
---

<p>PDF::API2::Lite – (do not use)</p> <h2>SYNOPSIS</h2>
<pre><code>    $pdf = PDF::API2::Lite-&gt;new;
    $pdf-&gt;page(595,842);
    $img = $pdf-&gt;image('some.jpg');
    $font = $pdf-&gt;corefont('Times-Roman');
    $font = $pdf-&gt;ttfont('TimesNewRoman.ttf');</code></pre><h2>DESCRIPTION</h2>
<p>This class is unmaintained (since 2007) and should not be used in new code. It combines many of the methods from PDF::API2 and PDF::API2::Content into a single class but isn't otherwise any easier to use.</p>
<p>There have been many improvements and clarifications made to the rest of the distribution that aren't reflected here, so the term &quot;Lite&quot; no longer applies. It remains solely for compatibility with existing legacy code.</p> <h2>METHODS</h2>
<dl> 
<dt>$pdf = PDF::API2::Lite-&gt;new</dt> 
 
<dt>$pdf-&gt;page</dt> 
 
<dt>$pdf-&gt;page $width,$height</dt> 
 
<dt>$pdf-&gt;page $llx, $lly, $urx, $ury</dt> 
<dd>Opens a new page.</dd> 
<dt>$pdf-&gt;mediabox $w, $h</dt> 
 
<dt>$pdf-&gt;mediabox $llx, $lly, $urx, $ury</dt> 
<dd>Sets the global mediabox.</dd> 
<dt>$pdf-&gt;saveas $file</dt> 
<dd>Saves the document (may not be modified later) and deallocates the pdf-structures.</dd> 
<dt>$font = $pdf-&gt;corefont $fontname</dt> 
<dd>Returns a new or existing adobe core font object. <p><b>Examples:</b></p>  <pre>    $font = $pdf-&gt;corefont('Times-Roman');
    $font = $pdf-&gt;corefont('Times-Bold');
    $font = $pdf-&gt;corefont('Helvetica');
    $font = $pdf-&gt;corefont('ZapfDingbats');
    </pre> </dd> 
<dt>$font = $pdf-&gt;ttfont $ttfile</dt> 
<dd>Returns a new or existing truetype font object. <p><b>Examples:</b></p>  <pre>    $font = $pdf-&gt;ttfont('TimesNewRoman.ttf');
    $font = $pdf-&gt;ttfont('/fonts/Univers-Bold.ttf');
    $font = $pdf-&gt;ttfont('../Democratica-SmallCaps.ttf');
    </pre> </dd> 
<dt>$font = $pdf-&gt;psfont($ps_file, [%options])</dt> 
<dd>Returns a new type1 font object. <p><b>Examples:</b></p>  <pre>    $font = $pdf-&gt;psfont('TimesRoman.pfa', -afmfile =&gt; 'TimesRoman.afm', -encode =&gt; 'latin1');
    $font = $pdf-&gt;psfont('/fonts/Univers.pfb', -pfmfile =&gt; '/fonts/Univers.pfm', -encode =&gt; 'latin2');
    </pre> </dd> 
<dt>$egs = $pdf-&gt;create_egs</dt> 
<dd>Returns a new extended-graphics-state object. <p><b>Examples:</b></p>  <pre>    $egs = $pdf-&gt;create_egs;
    </pre> </dd> 
<dt>$img = $pdf-&gt;image_jpeg $file</dt> 
<dd>Returns a new jpeg-image object.</dd> 
<dt>$img = $pdf-&gt;image_png $file</dt> 
<dd>Returns a new png-image object.</dd> 
<dt>$img = $pdf-&gt;image_tiff $file</dt> 
<dd>Returns a new tiff-image object.</dd> 
<dt>$img = $pdf-&gt;image_pnm $file</dt> 
<dd>Returns a new pnm-image object.</dd> 
<dt>$pdf-&gt;savestate</dt> 
<dd>Saves the state of the page.</dd> 
<dt>$pdf-&gt;restorestate</dt> 
<dd>Restores the state of the page.</dd> 
<dt>$pdf-&gt;egstate $egs</dt> 
<dd>Sets extended-graphics-state.</dd> 
<dt>$pdf-&gt;fillcolor $color</dt> 
<dd>Sets fillcolor.</dd> 
<dt>$pdf-&gt;strokecolor $color</dt> 
<dd>Sets strokecolor. <p><b>Defined color-names are:</b></p>  <pre>    aliceblue, antiquewhite, aqua, aquamarine, azure, beige, bisque, black, blanchedalmond,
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
    </pre> <p>or the rgb-hex-notation:</p>  <pre>    #rgb, #rrggbb, #rrrgggbbb and #rrrrggggbbbb
    </pre> <p>or the cmyk-hex-notation:</p>  <pre>    %cmyk, %ccmmyykk, %cccmmmyyykkk and %ccccmmmmyyyykkkk
    </pre> <p>or the hsl-hex-notation:</p>  <pre>    &amp;hsl, &amp;hhssll, &amp;hhhssslll and &amp;hhhhssssllll
    </pre> <p>and additionally the hsv-hex-notation:</p>  <pre>    !hsv, !hhssvv, !hhhsssvvv and !hhhhssssvvvv
    </pre> </dd> 
<dt>$pdf-&gt;linedash @dash</dt> 
<dd>Sets linedash.</dd> 
<dt>$pdf-&gt;linewidth $width</dt> 
<dd>Sets linewidth.</dd> 
<dt>$pdf-&gt;transform %opts</dt> 
<dd>Sets transformations (eg. translate, rotate, scale, skew) in pdf-canonical order. <p><b>Example:</b></p>  <pre>    $pdf-&gt;transform(
        -translate =&gt; [$x,$y],
        -rotate    =&gt; $rot,
        -scale     =&gt; [$sx,$sy],
        -skew      =&gt; [$sa,$sb],
    )
    </pre> </dd> 
<dt>$pdf-&gt;move $x, $y</dt> 
 
<dt>$pdf-&gt;line $x, $y</dt> 
 
<dt>$pdf-&gt;curve $x1, $y1, $x2, $y2, $x3, $y3</dt> 
 
<dt>$pdf-&gt;arc $x, $y, $a, $b, $alfa, $beta, $move</dt> 
 
<dt>$pdf-&gt;ellipse $x, $y, $a, $b</dt> 
 
<dt>$pdf-&gt;circle $x, $y, $r</dt> 
 
<dt>$pdf-&gt;rect $x,$y, $w,$h</dt> 
 
<dt>$pdf-&gt;rectxy $x1,$y1, $x2,$y2</dt> 
 
<dt>$pdf-&gt;poly $x1,$y1, ..., $xn,$yn</dt> 
 
<dt>$pdf-&gt;close</dt> 
 
<dt>$pdf-&gt;stroke</dt> 
 
<dt>$pdf-&gt;fill</dt> 
 
<dt>$pdf-&gt;fillstroke</dt> 
 
<dt>$pdf-&gt;image $imgobj, $x,$y, $w,$h</dt> 
 
<dt>$pdf-&gt;image $imgobj, $x,$y, $scale</dt> 
 
<dt>$pdf-&gt;image $imgobj, $x,$y</dt> 
<dd><b>Please Note:</b> The width/height or scale given is in user-space coordinates which is subject to transformations which may have been specified beforehand. <p>Per default this has a 72dpi resolution, so if you want an image to have a 150 or 300dpi resolution, you should specify a scale of 72/150 (or 72/300) or adjust width/height accordingly.</p> </dd> 
<dt>$pdf-&gt;textstart</dt> 
 
<dt>$pdf-&gt;textfont $fontobj,$size</dt> 
 
<dt>$txt-&gt;textleading $leading</dt> 
 
<dt>$pdf-&gt;text $string</dt> 
<dd>Applies the given text.</dd> 
<dt>$pdf-&gt;nl</dt> 
 
<dt>$pdf-&gt;textend</dt> 
 
<dt>$pdf-&gt;print $font, $size, $x, $y, $rot, $just, $text</dt> 
<dd>Convenience wrapper for shortening the textstart..textend sequence.</dd>
</dl>
