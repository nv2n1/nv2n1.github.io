---
title: "Graphics::ColorObject(3)"
name: "graphics-colorobject"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-colorobject/"
description: "Graphics::ColorObject – convert between color spaces"
---

<p>Graphics::ColorObject – convert between color spaces</p> <h2>SYNOPSIS</h2>
<pre><code>use Graphics::ColorObject;
  # rgb to hsv
  $color = Graphics::ColorObject-&gt;new_RGB([$r, $g, $b]);
  ($h, $s, $v) = @{ $color-&gt;as_HSV() };
  # one rgb space to another (NTSC to PAL)
  $color = Graphics::ColorObject-&gt;new_RGB([$r, $g, $b], space=&gt;'NTSC');
  ($r, $g, $b) = @{ $color-&gt;as_RGB(space=&gt;'PAL') };</code></pre><h2>ABSTRACT</h2>
<p>Use this module to convert between all the common color spaces. As a pure Perl module, it is not very fast, and so it you want to convert entire images quickly, this is probably not what you want. The emphasis is on completeness and accurate conversion.</p>
<p>Supported color spaces are: RGB (including sRGB, Apple, Adobe, CIE Rec 601, CIE Rec 709, CIE ITU, and about a dozen other RGB spaces), CMY, CMYK, HSL, HSV, XYZ, xyY, Lab, LCHab, Luv, LCHuv, YPbPr, YCbCr, YUV, YIQ, PhotoYCC.</p>
<p>Conversion between different RGB working spaces, and between different white-points, is fully supported.</p> <h2>DESCRIPTION</h2>
<p>For any supported color space XXX, there is one constructor new_XXX that creates a color using data in that color space, and one method as_XXX that returns the current color as expressed in that color space. For example, for RGB there is new_RGB and as_RGB. The color data is always passed as an array reference to a three-element array (four-element in the case of CMYK). Thus, to convert from RGB to HSL, you can use:</p>

<pre>  $color = Graphics::ColorObject-&gt;new_RGB([$r, $g, $b]);
  ($h, $s, $l) = @{ $color-&gt;as_HSL() };
</pre>
<p>The constructor can always take a hash of optional arguments in addition to the color value, namely the working RGB space and the white point. For example:</p>

<pre>  $color = Graphics::ColorObject-&gt;new_RGB([$r, $g, $b], space=&gt;'Adobe', white_point=&gt;'D65');
</pre>
<p>For a list of all supported color spaces, call Graphics::ColorObject-&gt;<b>list_colorspaces()</b>. For a list of all RGB working spaces and of all white points that this module supports, call Graphics::ColorObject-&gt;<b>list_rgb_spaces()</b> and Graphics::ColorObject-&gt;<b>list_white_points()</b>.</p>
<p>If not specified, the working RGB space will be sRGB. Many non-RGB conversions also rely on an implicit RGB space, and passing an RGB space as an option (either to the constructor or later) will have an effect on the values.</p> <h2>VARIOUS NOTES AND GOTCHAS</h2>
<p>Most conversions will return out-of-gamut values if necessary, because that way they are lossless and can be chained in calculations, or reversed to produce the original values. Many conversion methods will take an optional boolean &quot;clip&quot; parameter to restrict the returned values to be within gamut:</p>

<pre>  ($r, $g, $b) = @{ $color-&gt;as_RGB(space=&gt;'sRGB', clip=&gt;1) };
</pre>
<p>Currently clipping is supported in RGB, RGB-derived (HSL, CMY) and chroma-luma separated (YUV, etc) spaces, but not in XYZ-derived spaces. The only way to check whether a value is within gamut is to convert it with and without the clip option and compare the two results. An RGB value is within gamut simply if R, G and B are between 0 and 1, but other spaces can be much harder to check.</p>
<p>RGB values are non-linear (gamma-adjusted) floating-point values scaled in the range from 0 to 1. If you want integer values in the range 0..255, use the new_RGB255/as_RGB255 functions instead. If you want linear RGB (not gamma-adjusted) use RGB_to_linear_RGB([$r, $g, $b]).</p>
<p>Functions that use an angle value always express it in degrees from 0 to 360. That includes the hue H in HSL, HSV, LCHab and LCHuv. Use rad2deg and deg2rad from Math::Trig to convert to/from degrees if necessary.</p>
<p>There is some confusion in the naming of YUV and related (Y-something-something) colorspaces. Most of the time when &quot;YUV&quot; or &quot;YCC&quot; is used in software, for example in JPEG and MPEG2, that is actually YCbCr, a chroma-luma separated space with integer values of Y in the range [16..235], Cb and Cr in [16..240]. JPEG uses a modified YCbCr with values in [0..255] (which is not implemented in this module). As used here, YUV is a floating-point representation of the analog signal in PAL TV, YIQ is the same for NTSC TV, YPbPr is component analog video, and PhotoYCC or YCC is the Kodak PhotoCD standard.</p>
<p>The <b>set_white_point()</b> function can take arbitrary temperatures as well as the predefined standard illuminants. The valid range of temperatures is from 4000K to 25000K.</p> <h2>RECOMMENDATIONS</h2>
<p>Aside from converting from one space to another, what colorspace is the best one to use for a particular task? This section attempts to answer that question.</p>
<p>For &quot;generic&quot; RGB values, use sRGB (which is the default).</p>
<p>For 2D effects filters, use Lab (or LCHab).</p>
<p>For adjustment of brightness, saturation and hue, use LCHab or LSHab.</p>
<p>For compression, use YCbCr, or use YPbPr and convert to integer values in a way that makes sense in your application.</p>
<p>For representing data as colors, use Lab (straight lines between points in Lab are more-or-less uniform gradients, unlike straight lines in RGB, for example).</p> <h2>UPGRADING FROM 0.3a2 AND OLDER VERSIONS</h2>
<p>Version 0.4 and later are a complete rewrite from the previous major version, 0.3a2. The API is completely changed. The old API should be emulated exactly in all cases. Please test any code that uses this module when upgrading. If you encounter any strange behavior, please downgrade to 0.3a2 and email me a bug report. Additionally, the exact values returned by some functions may be slightly different, this is not a bug - the new values are (more) correct.</p> <h2>METHODS</h2> <h3>$color = Graphics::ColorObject-&gt;new_XYZ([$X, $Y, $Z])</h3> <h3>$color = Graphics::ColorObject-&gt;new_xyY([$x, $y, $Y])</h3> <h3>$color = Graphics::ColorObject-&gt;new_RGB([$R, $G, $B])</h3> <h3>$color = Graphics::ColorObject-&gt;new_RGB255([$R, $G, $B])</h3> <h3>$color = Graphics::ColorObject-&gt;new_RGBhex($rgbhex)</h3> <h3>$color = Graphics::ColorObject-&gt;new_Lab([$L, $a, $b])</h3> <h3>$color = Graphics::ColorObject-&gt;new_LCHab([$L, $C, $H])</h3> <h3>$color = Graphics::ColorObject-&gt;new_Luv([$L, $u, $v])</h3> <h3>$color = Graphics::ColorObject-&gt;new_LCHuv([$L, $C, $H])</h3> <h3>$color = Graphics::ColorObject-&gt;new_HSL([$H, $S, $L])</h3> <h3>$color = Graphics::ColorObject-&gt;new_HSV([$H, $S, $V])</h3> <h3>$color = Graphics::ColorObject-&gt;new_CMY([$C, $M, $Y])</h3> <h3>$color = Graphics::ColorObject-&gt;new_CMYK([$C, $M, $Y])</h3> <h3>$color = Graphics::ColorObject-&gt;new_YPbPr([$Y, $Pb, $Pr])</h3> <h3>$color = Graphics::ColorObject-&gt;new_YCbCr([$Y, $Cb, $Cr])</h3> <h3>$color = Graphics::ColorObject-&gt;new_YUV([$Y, $Cb, $Cr])</h3> <h3>$color = Graphics::ColorObject-&gt;new_YIQ([$Y, $I, $Q])</h3> <h3>$color = Graphics::ColorObject-&gt;new_PhotoYCC([$Y, $C1, $C2])</h3> <h3>($X, $Y, $Z) = @{ $color-&gt;<b>as_XYZ()</b> }</h3> <h3>($R, $G, $B) = @{ $color-&gt;<b>as_RGB()</b> }</h3> <h3>($R, $G, $B) = @{ $color-&gt;<b>as_RGB255()</b> }</h3> <h3>$hex = $color-&gt;<b>as_RGBhex()</b></h3> <h3>($x, $y, $Y) = @{ $color-&gt;<b>as_xyY()</b> }</h3> <h3>($L, $a, $b) = @{ $color-&gt;<b>as_Lab()</b> }</h3> <h3>($L, $C, $H) = @{ $color-&gt;<b>as_LCHab()</b> }</h3> <h3>($L, $u, $v) = @{ $color-&gt;<b>as_Luv()</b> }</h3> <h3>($L, $C, $H) = @{ $color-&gt;<b>as_LCHuv()</b> }</h3> <h3>($H, $S, $L) = @{ $color-&gt;<b>as_HSL()</b> }</h3> <h3>($H, $S, $V) = @{ $color-&gt;<b>as_HSV()</b> }</h3> <h3>($C, $M, $Y) = @{ $color-&gt;<b>as_CMY()</b> }</h3> <h3>($C, $M, $Y, $K) = @{ $color-&gt;<b>as_CMYK()</b> }</h3> <h3>($Y, $Pb, $Pr) = @{ $color-&gt;<b>as_YPbPr()</b> }</h3> <h3>($Y, $Cb, $Cr) = @{ $color-&gt;<b>as_YCbCr()</b> }</h3> <h3>($Y, $U, $V) = @{ $color-&gt;<b>as_YUV()</b> }</h3> <h3>($Y, $I, $Q) = @{ $color-&gt;<b>as_YIQ()</b> }</h3> <h3>($Y, $C1, $C2) = @{ $color-&gt;<b>as_PhotoYCC()</b> }</h3> <h3>$white_point = $color-&gt;<b>get_white_point()</b> Returns the name of the current white point. Value is one of the entries returned from list_white_points, such as &quot;D65&quot;, or a color temperature.</h3> <h3>$color-&gt;set_white_point(&quot;D65&quot;) Sets the current white point by name. Argument is one of the entries returned from list_white_points, or a temperature value like &quot;6800K&quot;. This changes the current color slightly since white-point adaptation is not completely reversible. This does not affect the current RGB space, thus it is possible to use RGB spaces at whitepoints other than those they were defined at.</h3> <h3>$rgb_space = $color-&gt;<b>get_rgb_space()</b> Returns the name of the current RGB color space. Value is one of the entries returned from list_rgb_spaces, such as &quot;NTSC&quot;.</h3> <h3>$color-&gt;set_rgb_space(&quot;NTSC&quot;) Sets the current RGB color space by name. Argument is one of the entries returned from list_rgb_spaces. This may change the current color if the old and new spaces have different white points.</h3> <h3>$color2 = $color-&gt;<b>copy()</b> Creates an exact duplicate of the current color.</h3> <h3>if ($color-&gt;equals($color2)) { ... } Checks if another color is the same as this one. Optionally takes an accuracy parameter which is the distance between the two colors as measured by the city-block metric in XYZ space (default accuracy is 0.01%).</h3> <h3>$d = $color-&gt;difference($color2) Calculates the difference between this color and another one. The difference measure is (approximately) perceptually uniform.</h3> <h3>@colorspaces = &amp;Graphics::ColorObject-&gt;<b>list_colorspaces()</b> Returns a list of all supported colorspaces.</h3> <h3>@rgb_spaces = &amp;Graphics::ColorObject-&gt;<b>list_rgb_spaces()</b> Returns a list of all supported RGB spaces. Some items are aliases, so the same space may be listed more than once under different names.</h3> <h3>@white_points = &amp;Graphics::ColorObject-&gt;<b>list_white_points()</b> Returns a list of all supported white points.</h3> <h3>EXPORT</h3>
<p>None by default. The 'all' tag causes the non-object-oriented interface to be exported, and you get all the XXX_to_YYY functions, for example RGB_to_XYZ. Please note that some of these functions need extra arguments in addition to the color value to be converted.</p> <h2>BUGS</h2>
<p>Backwards compatibility with versions before 0.4 is not very well tested.</p>
<p>This module will produce results that are, in some cases, different from other software. Most of the time that is not a bug in this module, but rather a case where the other software uses an approximate (trading accuracy for speed) algorithm. That is particularly true for YUV and related conversions which are often implemented using integer-math approximations. As far as possible, this module produces results which are exact according to the definitions in the relevant CIE/ITU or other standards.</p>
<p>Some color transformations are not exactly reversible. In particular, conversions between different white points are almost but not exactly reversible. This is not a bug.</p>
<p>There is no way to choose any other color-adaptation algorithm than the Bradford algorithm. That is probably ok since the Bradford algorithm is better than other algorithms (such as Von Kries or simple scaling).</p>
<p>There is no way to choose a RGB space other than the built-in ones.</p>
<p>Support for CMYK is very basic, it relies on assumptions that completely do not work in the physical world of subtractive pigment mixtures. If you tried to convert an image to CMYK directly for printing using these functions, the results will not be very good, to say the least.</p> <h2>TODO</h2>
<p>Add clipping to gamut for every color space.</p>
<p>Choose between several clipping algorithms (nearest, luminance-preserving, hue-preserving).</p>
<p>Add a simpler way to check whether something is within gamut.</p>
<p>Add user-defined RGB spaces.</p>
<p>Calculate RGB matrices from chromaticity coordinates.</p>
<p>Only load non-RGB matrices once at startup.</p>
<p>Add colorspaces: uvw, YOZ, RYB, others?</p>
<p>Add RGB spaces: ROMM, others?</p>
<p>Convert arrays of colors efficiently (maybe someday in C).</p> <h2>SEE ALSO</h2>
<p>The Color FAQ by Charles Poynton is one of the definitive references on the subject: http://www.poynton.com/notes/colour_and_gamma/ColorFAQ.txt</p>
<p>Bruce Lindbloom's web site contains a tremendous amount of information on color: http://www.brucelindbloom.com/index.html?Math.html</p> <h2>AUTHOR</h2>
<p>Alex Izvorski, &lt;izv@dslextreme.com&gt;</p>
<p>Alfred Reibenschuh &lt;alfredreibenschuh@yahoo.com&gt; was the original author for versions up to 0.3a2.</p>
<p>Many thanks to:</p>
<p>Alfred Reibenschuh &lt;alfredreibenschuh@yahoo.com&gt; for the previous versions of Graphics::ColorObject, and for the HSL/HSV/CMYK code.</p>
<p>Bruce Lindbloom &lt;info@brucelindbloom.com&gt; for providing a wealth of information on color space conversion and color adaptation algorithms, and for the precalculated RGB conversion matrices.</p>
<p>Charles Poynton &lt;colorfaq@poynton.com&gt; for the Color FAQ.</p>
<p>Timo Autiokari &lt;timo.autiokari@aim-dtp.net&gt; for information on white points.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2005 by Alex Izvorski</p>
<p>Portions Copyright 2001-2003 by Alfred Reibenschuh</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
