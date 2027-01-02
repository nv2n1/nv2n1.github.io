---
title: "PDL::Graphics::ColorSpace(3)"
name: "pdl-graphics-colorspace"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-colorspace/"
description: "PDL::Graphics::ColorSpace – colour-space conversions for PDL"
---

<p>PDL::Graphics::ColorSpace – colour-space conversions for PDL</p> <h2>SYNOPSIS</h2>
<pre><code>    use PDL::LiteF;
    use PDL::IO::Pic;
    use PDL::Graphics::ColorSpace;
    my $image_rgb = PDL-&gt;rpic('photo.jpg') if PDL-&gt;rpiccan('JPEG');
    # convert RGB value from [0,255] to [0,1]
    $image_rgb = $image_rgb-&gt;double / 255;
    my $image_xyz = $image_rgb-&gt;rgb_to_xyz( 'sRGB' );</code></pre><p>Or</p><pre><code>    my $image_xyz = rgb_to_xyz( $image_rgb, 'sRGB' );</code></pre><h2>DESCRIPTION</h2>
<p>Does image color space conversions such as RGB to XYZ and Lab to LCH. Derived from Graphics::ColorObject (Izvorski &amp; Reibenschuh, 2005) but since it's implemented in C and PDL, it runs *much* faster.</p>
<p>Often the conversion will return out-of-gamut values. Retaining out-of-gamut values allows chained conversions to be lossless and reverse conversions to produce the original values. You can clip the values to be within-gamut if necessary. Please check the specific color space for the gamut range.</p> <h2>COLOR SPACES</h2> <h3>RGB</h3>
<p>An RGB color space is any additive color space based on the RGB color model. A particular RGB color space is defined by the three chromaticities of the red, green, and blue additive primaries, and can produce any chromaticity that is the triangle defined by those primary colors. The complete specification of an RGB color space also requires a white point chromaticity and a gamma correction curve.</p>
<p>For more info on the RGB color space, see &lt;http://en.wikipedia.org/wiki/RGB_color_space&gt;.</p>
<p>This module expects and produces RGB values normalized to be in the range of [0,1]. If you have / need integer value between [0,255], divide or multiply the values by 255.</p> <h3>CMYK</h3>
<p>CMYK refers to the four inks used in some color printing: cyan, magenta, yellow, and key (black). The CMYK model works by partially or entirely masking colors on a lighter, usually white, background. The ink reduces the light that would otherwise be reflected. Such a model is called subtractive because inks &quot;subtract&quot; brightness from white.</p>
<p>In additive color models such as RGB, white is the &quot;additive&quot; combination of all primary colored lights, while black is the absence of light. In the CMYK model, it is the opposite: white is the natural color of the paper or other background, while black results from a full combination of colored inks. To save money on ink, and to produce deeper black tones, unsaturated and dark colors are produced by using black ink instead of the combination of cyan, magenta and yellow.</p>
<p>For more info, see &lt;http://en.wikipedia.org/wiki/CMYK_color_model&gt;.</p> <h3>HSL</h3>
<p>Hue, Saturation and Luminance (or brightness).</p>
<p>The HSL color space defines colors more naturally: Hue specifies the base color, the other two values then let you specify the saturation of that color and how bright the color should be.</p>
<p>Hue is specified here as degrees ranging from 0 to 360. There are 6 base colors:</p>

<pre>    0    red
    60    yellow
    120    green
    180    cyan
    240    blue
    300    magenta
    360    red
</pre>
<p>Saturation specifies the distance from the middle of the color wheel. So a saturation value of 0 (0%) means &quot;center of the wheel&quot;, i.e. a grey value, whereas a saturation value of 1 (100%) means &quot;at the border of the wheel&quot;, where the color is fully saturated.</p>
<p>Luminance describes how &quot;bright&quot; the color is. 0 (0%) means 0 brightness and the color is black. 1 (100%) means maximum brightness and the color is white.</p>
<p>For more info, see &lt;http://www.chaospro.de/documentation/html/paletteeditor/colorspace_hsl.htm&gt;.</p> <h3>XYZ and xyY</h3>
<p>The CIE XYZ color space was derived the CIE RGB color space. XYZ are three hypothetical primaries. Y means brightness, Z is quasi-equal to blue stimulation, and X is a mix which looks like red sensitivity curve of cones. All visible colors can be represented by using only positive values of X, Y, and Z. The main advantage of the CIE XYZ space (and any color space based on it) is that this space is completely device-independent.</p>
<p>For more info, see &lt;http://en.wikipedia.org/wiki/CIE_1931_color_space&gt;.</p> <h3>Lab</h3>
<p>A Lab color space is a color-opponent space with dimension L for lightness and a and b for the color-opponent dimensions, based on nonlinearly compressed CIE XYZ color space coordinates. It's derived from the &quot;master&quot; space CIE 1931 XYZ color space but is more perceptually uniform than XYZ. The Lab space is relative to the white point of the XYZ data they were converted from. Lab values do not define absolute colors unless the white point is also specified.</p>
<p>For more info, see &lt;http://en.wikipedia.org/wiki/Lab_color_space&gt;.</p> <h3>LCH</h3>
<p>This is possibly a little easier to comprehend than the Lab colour space, with which it shares several features. It is more correctly known as L*C*H*. Essentially it is in the form of a sphere. There are three axes; L* and C* and H°.</p>
<p>The L* axis represents Lightness. This is vertical; from 0, which has no lightness (i.e. absolute black), at the bottom; through 50 in the middle, to 100 which is maximum lightness (i.e. absolute white) at the top.</p>
<p>The C* axis represents Chroma or &quot;saturation&quot;. This ranges from 0 at the centre of the circle, which is completely unsaturated (i.e. a neutral grey, black or white) to 100 or more at the edge of the circle for very high Chroma (saturation) or &quot;colour purity&quot;.</p>
<p>If we take a horizontal slice through the centre, we see a coloured circle. Around the edge of the circle we see every possible saturated colour, or Hue. This circular axis is known as H° for Hue. The units are in the form of degrees° (or angles), ranging from 0 (red) through 90 (yellow), 180 (green), 270 (blue) and back to 0.</p>
<p>For more info, see &lt;http://www.colourphil.co.uk/lab_lch_colour_space.html&gt;.</p> <h2>OPTIONS</h2>
<p>Some conversions require specifying the RGB space which includes gamma curve and white point definitions. Supported RGB spaces include (aliases in square brackets):</p>

<pre>    Adobe RGB (1998) [Adobe]
    Apple RGB [Apple]
    BestRGB
    Beta RGB
    BruceRGB
    CIE
    ColorMatch
    DonRGB4
    ECI
    Ekta Space PS5
    NTSC [601] [CIE Rec 601]
    PAL/SECAM [PAL] [CIE ITU]
    ProPhoto
    SMPTE-C [SMPTE]
    WideGamut
    sRGB [709] [CIE Rec 709]
    lsRGB
</pre>
<p>You can also add custom RGB space definitions via the function add_rgb_space. Alternatively, as of 0.202 you can directly supply the function with a hash-ref in the same format.</p> <h2>CONVERSIONS</h2>
<p>Some conversions, if not already included as functions, can be achieved by chaining existing functions. For example, LCH to HSV conversion can be achieved by chaining lch_to_rgb and rgb_to_hsv:</p>

<pre>    my $hsv = rgb_to_hsv( lch_to_rgb( $lch, 'sRGB' ), 'sRGB' );
</pre>
<p>To generate a local diagram of what conversions are available between formats, using GraphViz, you can use this script:</p>

<pre>  use blib;
  use PDL::Graphics::ColorSpace;
  print &quot;digraph {\n&quot;;
  print join(' -&gt; ', split /_to_/), &quot;\n&quot;
    for grep !/^_/ &amp;&amp; /_to_/, @PDL::Graphics::ColorSpace::EXPORT_OK;
  print &quot;}\n&quot;;
  # then:
  perl scriptname &gt;d.dot; dot -Tsvg d.dot &gt;d.svg; display d.svg
</pre>
<p>(As of 0.202, this is everything to and from &quot;rgb&quot;, plus &quot;xyz&quot; &lt;-&gt; &quot;lab&quot; &lt;-&gt; &quot;lch&quot;)</p> <h2>FUNCTIONS</h2> <h3>rgb_to_cmyk</h3>
<pre> Signature: (rgb(c=3); [o]cmyk(d=4))
 Types: (double)
</pre>
<p>Converts an RGB color triple to an CMYK color quadruple.</p>
<p>The first dimension of the ndarrays holding the rgb values must be size 3, i.e. the dimensions must look like (3, m, n, ...). The first dimension of the ndarrays holding the cmyk values must be size 4.</p>
<p>Usage:</p>

<pre>    my $cmyk = rgb_to_cmyk( $rgb );
</pre>
<p>Broadcasts over its inputs.</p>
<p>If &quot;rgb_to_cmyk&quot; encounters a bad value in any of the R, G, or B values the output ndarray will be marked as bad and the associated C, M, Y, and K values will all be marked as bad.</p> <h3>cmyk_to_rgb</h3>
<pre> Signature: (cmyk(d=4); [o]rgb(c=3))
 Types: (double)
</pre>
<p>Converts an CMYK color quadruple to an RGB color triple</p>
<p>The first dimension of the ndarrays holding the cmyk values must be size 4, i.e. the dimensions must look like (4, m, n, ...). The first dimension of the ndarray holding the rgb values must be 3.</p>
<p>Usage:</p>

<pre>    my $rgb = cmyk_to_rgb( $cmyk );
</pre>
<p>Broadcasts over its inputs.</p>
<p>If &quot;cmyk_to_rgb&quot; encounters a bad value in any of the C, M, Y, or K quantities, the output ndarray will be marked as bad and the associated R, G, and B color values will all be marked as bad.</p> <h3>rgb_to_hsl</h3>
<pre> Signature: (rgb(c=3); [o]hsl(c=3))
 Types: (double)
</pre>
<p>Converts an RGB color triple to an HSL color triple.</p>
<p>The first dimension of the ndarrays holding the hsl and rgb values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>Usage:</p>

<pre>    my $hsl = rgb_to_hsl( $rgb );
</pre>
<p>Can operate inplace with &quot;rgb&quot; as output &quot;hsl&quot;. Broadcasts over its inputs.</p>
<p>If &quot;rgb_to_hsl&quot; encounters a bad value in any of the R, G, or B values the output ndarray will be marked as bad and the associated H, S, and L values will all be marked as bad.</p> <h3>hsl_to_rgb</h3>
<pre> Signature: (hsl(c=3); [o]rgb(c=3))
 Types: (double)
</pre>
<p>Converts an HSL color triple to an RGB color triple</p>
<p>The first dimension of the ndarrays holding the hsl and rgb values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>Usage:</p>

<pre>    my $rgb = hsl_to_rgb( $hsl );
</pre>
<p>Can operate inplace with &quot;hsl&quot; as output &quot;rgb&quot;. Broadcasts over its inputs.</p>
<p>If &quot;hsl_to_rgb&quot; encounters a bad value in any of the H, S, or V quantities, the output ndarray will be marked as bad and the associated R, G, and B color values will all be marked as bad.</p> <h3>rgb_to_hsv</h3>
<pre> Signature: (rgb(c=3); [o]hsv(c=3))
 Types: (double)
</pre>
<p>Converts an RGB color triple to an HSV color triple.</p>
<p>The first dimension of the ndarrays holding the hsv and rgb values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>Usage:</p>

<pre>    my $hsv = rgb_to_hsv( $rgb );
</pre>
<p>Can operate inplace with &quot;rgb&quot; as output &quot;hsv&quot;. Broadcasts over its inputs.</p>
<p>If &quot;rgb_to_hsv&quot; encounters a bad value in any of the R, G, or B values the output ndarray will be marked as bad and the associated H, S, and V values will all be marked as bad.</p> <h3>hsv_to_rgb</h3>
<pre> Signature: (hsv(c=3); [o]rgb(c=3))
 Types: (double)
</pre>
<p>Converts an HSV color triple to an RGB color triple</p>
<p>The first dimension of the ndarrays holding the hsv and rgb values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>Usage:</p>

<pre>    my $rgb = hsv_to_rgb( $hsv );
</pre>
<p>Can operate inplace with &quot;hsv&quot; as output &quot;rgb&quot;. Broadcasts over its inputs.</p>
<p>If &quot;hsv_to_rgb&quot; encounters a bad value in any of the H, S, or V quantities, the output ndarray will be marked as bad and the associated R, G, and B color values will all be marked as bad.</p> <h3>xyY_to_xyz</h3>
<pre> Signature: (xyY(c=3); [o]xyz(c=3))
 Types: (double)
</pre>

<pre> $xyz = xyY_to_xyz($xyY);
 xyY_to_xyz($xyY, $xyz);    # all arguments given
 $xyz = $xyY-&gt;xyY_to_xyz;   # method call
 $xyY-&gt;xyY_to_xyz($xyz);
 $xyY-&gt;inplace-&gt;xyY_to_xyz; # can be used inplace
 xyY_to_xyz($xyY-&gt;inplace);
</pre>
<p>Internal function for white point calculation. Use it if you must.</p>
<p>Can operate inplace with &quot;xyY&quot; as output &quot;xyz&quot;. Broadcasts over its inputs.</p>
<p>&quot;xyY_to_xyz&quot; processes bad values. It will set the bad-value flag of all output ndarrays if the flag is set for any of the input ndarrays.</p> <h3>lab_to_lch</h3>
<pre> Signature: (lab(c=3); [o]lch(c=3))
 Types: (double)
</pre>
<p>Converts an Lab color triple to an LCH color triple.</p>
<p>The first dimension of the ndarrays holding the lab values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>Usage:</p>

<pre>    my $lch = lab_to_lch( $lab );
</pre>
<p>Can operate inplace with &quot;lab&quot; as output &quot;lch&quot;. Broadcasts over its inputs.</p>
<p>If &quot;lab_to_lch&quot; encounters a bad value in any of the L, a, or b values the output ndarray will be marked as bad and the associated L, C, and H values will all be marked as bad.</p> <h3>lch_to_lab</h3>
<pre> Signature: (lch(c=3); [o]lab(c=3))
 Types: (double)
</pre>
<p>Converts an LCH color triple to an Lab color triple.</p>
<p>The first dimension of the ndarrays holding the lch values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>Usage:</p>

<pre>    my $lab = lch_to_lab( $lch );
</pre>
<p>Can operate inplace with &quot;lch&quot; as output &quot;lab&quot;. Broadcasts over its inputs.</p>
<p>If &quot;lch_to_lab&quot; encounters a bad value in any of the L, C, or H values the output ndarray will be marked as bad and the associated L, a, and b values will all be marked as bad.</p> <h3>rgb_to_linear</h3>
<pre> Signature: (rgb(c=3); gamma(); [o]out(c=3))
 Types: (double)
</pre>
<p>Converts an RGB color triple (presumably with gamma) to an RGB color triple with linear values.</p>
<p>Usage:</p>

<pre>    my $rgb_linear = rgb_to_linear( $gammaed, 2.2 );
</pre>
<p>Can operate inplace with &quot;rgb&quot; as output &quot;out&quot;. Broadcasts over its inputs.</p>
<p>If &quot;rgb_to_linear&quot; encounters a bad value in any of the R, G, or B values the output ndarray will be marked as bad and the associated R, G, and B values will all be marked as bad.</p> <h3>rgb_from_linear</h3>
<pre> Signature: (rgb(c=3); gamma(); [o]out(c=3))
 Types: (double)
</pre>
<p>Converts an RGB color triple (presumably linear) to an RGB color triple with the specified gamma.</p>
<p>Usage:</p>

<pre>    my $gammaed = rgb_from_linear( $rgb_linear, 2.2 );
</pre>
<p>Can operate inplace with &quot;rgb&quot; as output &quot;out&quot;. Broadcasts over its inputs.</p>
<p>If &quot;rgb_from_linear&quot; encounters a bad value in any of the R, G, or B values the output ndarray will be marked as bad and the associated R, G, and B values will all be marked as bad.</p> <h3>rgb_to_xyz</h3>
<p>Converts an RGB color triple to an XYZ color triple.</p>
<p>The first dimension of the ndarrays holding the rgb values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>If &quot;rgb_to_xyz&quot; encounters a bad value in any of the R, G, or B values the output ndarray will be marked as bad and the associated X, Y, and Z values will all be marked as bad.</p>
<p>Usage:</p>

<pre>    my $xyz = rgb_to_xyz( $rgb, 'sRGB' );
    my $xyz = rgb_to_xyz( $rgb, \%rgb_spec );
</pre> <h3>xyz_to_rgb</h3>
<p>Converts an XYZ color triple to an RGB color triple.</p>
<p>The first dimension of the ndarrays holding the xyz and rgb values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>If &quot;xyz_to_rgb&quot; encounters a bad value in any of the X, Y, or Z values the output ndarray will be marked as bad and the associated R, G, and B values will all be marked as bad.</p>
<p>Usage:</p>

<pre>    my $rgb = xyz_to_rgb( $xyz, 'sRGB' );
    my $rgb = xyz_to_rgb( $xyz, \%rgb_spec );
</pre> <h3>xyz_to_lab</h3>
<p>Converts an XYZ color triple to an Lab color triple.</p>
<p>The first dimension of the ndarrays holding the xyz values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>If &quot;xyz_to_lab&quot; encounters a bad value in any of the X, Y, or Z values the output ndarray will be marked as bad and the associated L, a, and b values will all be marked as bad.</p>
<p>Usage:</p>

<pre>    my $lab = xyz_to_lab( $xyz, 'sRGB' );
    my $lab = xyz_to_lab( $xyz, \%rgb_spec );
</pre> <h3>lab_to_xyz</h3>
<p>Converts an Lab color triple to an XYZ color triple.</p>
<p>The first dimension of the ndarrays holding the lab values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>If &quot;lab_to_xyz&quot; encounters a bad value in any of the L, a, or b values the output ndarray will be marked as bad and the associated X, Y, and Z values will all be marked as bad.</p>
<p>Usage:</p>

<pre>    my $xyz = lab_to_xyz( $lab, 'sRGB' );
    my $xyz = lab_to_xyz( $lab, \%rgb_spec );
</pre> <h3>rgb_to_lch</h3>
<p>Converts an RGB color triple to an LCH color triple.</p>
<p>The first dimension of the ndarrays holding the rgb values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>If &quot;rgb_to_lch&quot; encounters a bad value in any of the R, G, or B values the output ndarray will be marked as bad and the associated L, C, and H values will all be marked as bad.</p>
<p>Usage:</p>

<pre>    my $lch = rgb_to_lch( $rgb, 'sRGB' );
    my $lch = rgb_to_lch( $rgb, \%rgb_spec );
</pre> <h3>lch_to_rgb</h3>
<p>Converts an LCH color triple to an RGB color triple.</p>
<p>The first dimension of the ndarrays holding the lch values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>If &quot;lch_to_rgb&quot; encounters a bad value in any of the L, C, or H values the output ndarray will be marked as bad and the associated R, G, and B values will all be marked as bad.</p>
<p>Usage:</p>

<pre>    my $rgb = lch_to_rgb( $lch, 'sRGB' );
    my $rgb = lch_to_rgb( $lch, \%rgb_spec );
</pre> <h3>rgb_to_lab</h3>
<p>Converts an RGB color triple to an LAB color triple.</p>
<p>The first dimension of the ndarrays holding the rgb values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>If &quot;rgb_to_lab&quot; encounters a bad value in any of the R, G, or B values the output ndarray will be marked as bad and the associated L, A, and B values will all be marked as bad.</p>
<p>Usage:</p>

<pre>    my $lab = rgb_to_lab( $rgb, 'sRGB' );
    my $lab = rgb_to_lab( $rgb, \%rgb_spec );
</pre> <h3>lab_to_rgb</h3>
<p>Converts an LAB color triple to an RGB color triple.</p>
<p>The first dimension of the ndarrays holding the lab values must be size 3, i.e. the dimensions must look like (3, m, n, ...).</p>
<p>If &quot;lab_to_rgb&quot; encounters a bad value in any of the L, A, or B values the output ndarray will be marked as bad and the associated R, G, and B values will all be marked as bad.</p>
<p>Usage:</p>

<pre>    my $rgb = lab_to_rgb( $lab, 'sRGB' );
    my $rgb = lab_to_rgb( $lab, \%rgb_spec );
</pre> <h3>add_rgb_space</h3>
<p>Supports adding custom RGB space definitions. The &quot;m&quot; and &quot;white_point&quot; can be supplied as PDL ndarrays if desired. As of 0.202, you don't need to provide an &quot;mstar&quot; since the inverse of the &quot;m&quot; will be calculated (once) as a default.</p>
<p>Usage:</p>

<pre>    my %custom_space = (
        custom_1 =&gt; {
          'gamma' =&gt; '2.2',
          'm' =&gt; [
                   [
                     '0.467384242424242',
                     '0.240995',
                     '0.0219086363636363'
                   ],
                   [
                     '0.294454030769231',
                     '0.683554',
                     '0.0736135076923076'
                   ],
                   [
                     '0.18863',
                     '0.075452',
                     '0.993451333333334'
                   ]
                 ],
          'white_point' =&gt; [
                             '0.312713',
                             '0.329016'
                           ],
        },
        custom_2 =&gt; { ... },
    );
    add_rgb_space( \%custom_space );
    my $rgb = lch_to_rgb( $lch, 'custom_1' );
</pre> <h2>SEE ALSO</h2>
<p>Graphics::ColorObject</p> <h2>AUTHOR</h2>
<p>~~~~~~~~~~~~ ~~~~~ ~~~~~~~~ ~~~~~ ~~~ `` &gt;&lt;(((&quot;&gt;</p>
<p>Copyright (C) 2012 Maggie J. Xiong &lt;maggiexyz+github@gmail.com&gt;</p>
<p>Original work sponsored by Shutterstock, LLC &lt;http://www.shutterstock.com/&gt;</p>
<p>All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation as described in the file COPYING in the PDL distribution.</p>
