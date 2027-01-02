---
title: "Graphics::Toolkit::Color::Space::Hub(3)"
name: "graphics-toolkit-color-space-hub"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-toolkit-color-space-hub/"
description: "Graphics::Toolkit::Color::Space::Hub – (de-)convert and deformat color value tuples"
---

<p>Graphics::Toolkit::Color::Space::Hub – (de-)convert and deformat color value tuples</p> <h2>SYNOPSIS</h2>
<p>Central store for all color space objects, which hold color space specific information and algorithms. Home to all methods that have to iterate over all color spaces.</p><pre><code>    use Graphics::Toolkit::Color::Space::Hub;
    my $true = Graphics::Toolkit::Color::Space::Hub::is_space( 'HSL' );
    my $HSL = Graphics::Toolkit::Color::Space::Hub::get_space( 'HSL');
    my $RGB = Graphics::Toolkit::Color::Space::Hub::default_space();
    Graphics::Toolkit::Color::Space::Hub::space_names();     # all space names and aliases
    $HSL-&gt;normalize([240,100, 0]);         # 2/3, 1, 0
    $HSL-&gt;convert([240, 100, 0], 'RGB');   #   0, 0, 1
    $HSL-&gt;deconvert([0, 0, 1], 'RGB');     # 2/3, 1, 0
    $RGB-&gt;denormalize([0, 0, 1]);          #   0, 0, 255
    $RGB-&gt;format([0, 0, 255], 'hex');      #   '#0000ff'
    # [0, 0, 255] , 'RGB'
    my ($values, $space_name) = Graphics::Toolkit::Color::Space::Hub::deformat( '#0000ff' );</code></pre><h2>DESCRIPTION</h2>
<p>This module is supposed to be used only internally and not directly by the user, unless he wants to add his own color space. Therefore it exports no symbols and the methods are much less DWIM then the main module. But lot of important documentation is still here.</p> <h2>COLOR SPACES</h2>
<p>Up next, a listing of all supported color spaces. These are mathematical constructs that associate each color with a point inside this space. The numerical values of a color definition become coordinates along axis that express different properties. The closer two colors are along an axis the more similar are they in that property. All color spaces are finite and only certain value ranges along an axis are acceptable. Most spaces have 3 dimensions (axis) and are completely lineary like in Euclidean (everyday) geometry. A few spaces have more axis and some spaces are cylindrical. That means that some axis are not lines but circles and the associated value descibes an angle.</p>
<p>Color definitions contain either the name of a space or the names of its axis (long or short). If the space name or its long alias is used, the values have to be provided in the same order as the axis described here.</p>
<p>Color space or axis names may be written in any combination of upper and lower case characters, but I recommended to use the spelling presented here. Each axis has also two specific names, one long and one short, which are in rare cases equal. To define a color according a space you need to provide for each axis one value, that is inside the required value range and of a specificed type (int or real with amount of decimals).</p>
<p>While I acknowledge that some of the spaces below should be called systems to be technically correct, they still will be called spaces here, because the main goal of this software is seamless interoperabilitiy between them.</p> <h3>RGB</h3>
<p>... is the default color space of this CPAN module. It is used by most computer hardware like monitors and follows the logic of additive color mixing as produced by an overlay of three colored light beams. The sum of all colors will be white, as in opposite to subtractive mixing. Its is a completely Cartesian (Euclidean) 3D space and thus a RGB tuple consists of three integer values:</p>
<p><b>red</b> (short <b>r</b>) range: 0 .. 255, <b>green</b> (short <b>g</b>) range: 0 .. 255 and <b>blue</b> (short <b>b</b>) range: 0 .. 255. A higher value means a stronger beam of that base color flows into the mix above a black background, so that black is (0,0,0), white (255,255,255) and a pure red (fully saturated color) is (255, 0, 0).</p> <h3>CMY</h3>
<p>is the opposite of &quot;RGB&quot; since it follows the logic of subtractive color mixing as used in printing. Think of it as the amount of colored ink on white paper, so that white is (0,0,0) and black (1,1,1). It uses normalized real value ranges: 0 .. 1. An CMY tuple has also three values:</p>
<p><b>cyan</b> (short <b>c</b>) is the inverse of <i>red</i>, <b>magenta</b> (short <b>m</b> ) is inverse to <i>green</i> and <b>yellow</b> (short <b>y</b>) is inverse of <i>blue</i>.</p> <h3>CMYK</h3>
<p>is an extension of &quot;CMY&quot; with a fourth value named <b>key</b> (short <b>k</b>), which is the amount of black ink mixed into the CMY color. It also has an normalized range of 0 .. 1. This should not bother you since you are free to change the range at you preference.</p> <h3>HSL</h3>
<p>.. is a cylindrical space that orders colors along cognitive properties. The first dimension is the angular one and it rotates in 360 degrees around the rainbow of fully saturated colors: 0 = red, 15 approximates orange, 60 - yellow 120 - green, 180 - cyan, 240 - blue, 270 - violet, 300 - magenta, 330 - pink. 0 and 360 points to the same coordinate. This module only outputs 0, even if accepting 360 as input. Thes second, linear dimension (axis) measures the distance between a point the the center column of the cylinder at the same height, no matter in which direction. The center column has the value 0 (white .. gray .. black) and the outer mantle of the cylinder contains the most saturated, purest colors. The third, vertical axis reaches from bottom value 0 (always black no matter the other values) to 100 (always white no matter the other values). In summary: HSL needs three integer values: <b>hue</b> (short <b>h</b>) (0 .. 359), <b>saturation</b> (short <b>s</b>) (0 .. 100) and <b>lightness</b> (short <b>l</b>) (0 .. 100).</p> <h3>HSV</h3>
<p>... is also cylindrical but can be shaped like a cone. Similar to HSL we have <b>hue</b> and <b>saturation</b>, but the third axis is named <b>value</b> (short <b>v</b>). In HSL we always get white, when <i>lightness</i> is 100. In HSV additionally <i>saturation</i> has to be zero to get white. When <i>saturation</i> is 100 and <i>value</i> is 100 we have the purest, most sturated color of whatever <i>hue</i> sets. So unlike in &quot;HSL&quot;, here every color has its unique coordinates.</p> <h3>HSB</h3>
<p>Is an alias to &quot;HSV&quot;, just the <i>value</i> axis is renamed with <b>brightness</b> (<b>b</b>).</p> <h3>HWB</h3>
<p>An inverted &quot;HSV&quot;, where the saturated, pure colors are on the center column of the cylinder. It still has the same circular <b>hue</b> dimension with an integer range of 0 .. 360. The other two, linear dimensions (also 0 .. 100 inter range with optional suffix '%') are <b>whiteness</b> (<b>w</b>) and <b>blackness</b> (<b>b</b>). They desribe how much white or black are mixed into the pure hue. If both are zero, than we have a pure color. <i>whiteness</i> of 100 always leads to white and <i>blackness</i> of 100 always leads to black. The space is truncated as a cone so the sum of <i>whiteness</i> and <i>blackness</i> can never be greater than 100.</p> <h3>NCol</h3>
<p>Is a more human readable variant of the &quot;HWB&quot; space with an altered <b>hue</b> values, that consists of a letter and two digits. The letter demarks one of the six areas around the rainbow. <b>R</b> is <i>Red</i>, <b>Y</b> (<i>Yellow</i>), <b>G</b> (<i>Green</i>), <b>C</b> (<i>Cyan</i>), <b>B</b> (<i>Blue</i>), <b>M</b> (<i>Magenta</i>). The two digits after this letter are an angular value, measuring the distance between the pure color (as stated by the letter) and the described color (toward the next color on the rainbow). The <b>whiteness</b> and <b>blackness</b> axis have integer values with the suffix <i>'%'</i>, since they are percentual values as well.</p> <h3>YIQ</h3>
<p>Is a space developed for <i>NTSC</i> to broadcast a colored television signal, which is still compatible with black and white TV. It achieves this by sending the <b>luminance</b> (short <i>y</i>) (sort of brightness with real range of 0 .. 1) in channel number one, which is all black and white TV needs. Additionally we have the axis of <b>in-phase</b> (short <b>i</b>) (cyan - orange - balance, range -0.5959 .. 0.5959) and <b>quadrature</b> (short <b>q</b>) (magenta - green - balance, range: -0.5227 .. 0.5227).</p> <h3>YUV</h3>
<p>Is a slightly altered version of YIQ for the <i>PAL</i> TV standard. We use a variant called <b>YPbPr</b>, which can also be used as space name. It has computation friendly value ranges and is still relevant in video and image formats and compression algorithms, but under the name <i>YCbCr</i>. The only difference is that <i>YCbCr</i> works with digital values but this module computes with real (analogue) value to enable any precision the user might prefer. To make this clear, this space holds the name <b>YPbPr</b>. It has three Cartesian axis: 1. <b>luma</b> (short <b>y</b>) with a real value range of 0..1, 2. <b>Pb</b> (short <i>u</i>, -0.5 .. 0.5) and 3. &quot;Pr&quot; (short <i>v</i>, -0.5 .. 0.5). (see also &quot;CIELUV&quot;)</p> <h3>CIEXYZ</h3>
<p>this space (alias <b>XYZ</b>) has the axis <b>X</b>, <b>Y</b> and <b>Z</b> (long and short names are same this time), that refer to the red, green and blue receptors (cones) in the retina (on the back side of the eye). Because those cones measure a lot more left and right than just exactly those colors, they got these technical names. The values in that space tell you about the amount of chemical and neurological activity a color produces inside the eye. The values range of &quot;X&quot;, &quot;Y&quot; and &quot;Z&quot; go from zero to to 0.95047, 1 and 1.08883 respectively. These values are due to the use of the standard luminant <i>D65</i>, which holds true for all CIE spaces in GTC.</p> <h3>CIELAB</h3>
<p>(alias <b>LAB</b>) is a derivate of &quot;CIEXYZ&quot; that reorderes the colors along axis that reflect how the brain processes them. It uses three information channels. One named <b>L</b> (lightness) with a real value range of (0 .. 100). Second is channel (<b>a</b>, that reaches from red to green (-500 .. 500) and thirdly <b>b</b> from yellow to blue (-200 .. 200). Values will be displayed with three decimals. The long names of the axis names contain a '*' and are thus: <b>L*</b>, <b>a*</b> and <b>b*</b>. The <i>a</i> and <i>b</i> axis reflect the opponent color theory.</p> <h3>CIELUV</h3>
<p>(alias <b>LUV</b>) is a more perceptually uniform version of &quot;CIELAB&quot; and the axis <i>a</i> and <i>b</i> got renamed to <i>u</i> and <i>v</i> (see &quot;YUV&quot;) but did not change their meaning. It has also three Cartesian dimension named <b>L*</b>, <b>u*</b> and <b>v*</b>, (short names have only the first letter of these names). Their have real valued ranges, which are 0 .. 100, -134 .. 220 and -140 .. 122.</p> <h3>CIELCHab</h3>
<p>(alias <b>LCH</b>) is the cylindrical version of the &quot;CIELAB&quot; with the dimensions <b>luminance</b>, <b>chroma</b> and <b>hue</b> - in short <b>l</b>, <b>c</b> and <b>h</b>. The real valued ranges are from zero to 100, 539 and 360 respectively. Like with the &quot;HSL&quot; and &quot;HSV&quot;, hue is the circular dimensions and its values are meant as degrees in a circle. For gray colors in the middle column the value <i>chroma</i> has no importance and will be in this implementation implementation alsway be zero.</p> <h3>CIELCHuv</h3>
<p>(alias <b>LCHuv</b>) is the cylindrical version of the &quot;CIELUV&quot; and works similar to CIELCHab except the real valued range of <b>chroma</b> is (0 .. 261) and the space has no alias name.</p> <h3>OKLAB</h3>
<p>is a modern improvement of &quot;CIELAB&quot; by Bjoern Ottosson with no alias name and for nicer color transitions and better numeric behaviour. The axis long names are same as the same ones: <b>L</b> with values (0 .. 1), <b>a</b> and <b>b</b> with both (-0.5 .. 0.5). If you want to use it like in <b>CSS</b>, just add &quot;range =&gt; [100, [-120,120], [-120,120]], suffix =&gt; '%'&quot;.</p> <h3>OKLCH</h3>
<p>is the cylindrical variant of &quot;OKLAB&quot; just parallels &quot;CIELCHab&quot;. The axis names are again: <b>luminance</b>, <b>chroma</b> and <b>hue</b> - in short: <b>l</b>, <b>c</b> and <b>h</b>. Value ranges are similar as in &quot;OKLAB&quot;: <i>luminance</i> 0 .. 1 (normal), <i>chroma</i> 0 .. 0.5 I and &lt;hue&gt; are angles of 0 .. 360 degrees. Also if you prefer a <b>CSS</b> compatible format, use &quot;range =&gt; [100, 120, 360]&quot; and a preferred suffix.</p> <h3>HunterLAB</h3>
<p>predecessor of &quot;CIELAB&quot; by Richard S. Hunter with no alias name and slightly different color transitions on yellow-blue-direction. The axis have same long and short names: <b>L</b> with normal values (0 .. 1), <b>a</b> -172.30 .. 172.30 and <b>b</b> -67.20 .. 67.20.</p> <h2>RANGES</h2>
<p>As pointed out in the previous paragraph, each dimension of color space has its default range. However, one can demand custom value ranges, if the method accepts a range decriptor as argument. If so, the following values are accepted:</p>

<pre>    'normal'          real value range from 0 ..   1 (default)
    'percent'         real value range from 0 .. 100
     number           integer range from zero to that number
    [0 1]             real number range from 0 to 1, same as 'normal'
    [min max]         range from min .. max, int if both numbers are int
    [min max 'int']   integer range from min .. max
    [min max 'real']  real number range from min .. max
</pre>
<p>The whole definition has to be an ARRAY ref. Each element is the range definition of one dimension. If the definition is not an ARRAY but a single value it is applied as definition of every dimension.</p> <h2>FORMATS</h2>
<p>Unless stated otherwise, these formats are available in all color spaces.</p> <h3>list</h3>
<p>A list of values, the first being the name of the color space. The name can be omitted, if it is the default color space (&quot;RGB&quot;). Default format of the output method &quot;values&quot;.</p>

<pre>    (10, 20, 30)
    ('XYZ', 15, 3.53, 37.1)
</pre> <h3>named_array</h3>
<p>The same with squared brackets around.</p>

<pre>    [RGB =&gt; 10, 20, 30]
</pre> <h3>named_string</h3>
<p>Same inside a quotes.</p>

<pre>    'RGB: 10, 20, 30'
</pre> <h3>css_string</h3>
<p>Strings for usage in CSS, SVG files and alike. Here are commas optional. There are to spots where space is not allowed: 1. Between the the space name and opening bracket and between axis value and value suffix (here '%').</p>

<pre>    'rgb(10, 20, 30)'
    'hsl(10  20%  30%)'
</pre> <h3>hex_string</h3>
<p>String for websites and alike, RGB only. Long and short form can be read and output is long form only.</p>

<pre>    '#1020FF'
    '#12F'
</pre> <h3>hash</h3>
<p>Hash reference with long axis names.</p>

<pre>    { red =&gt; 10, green =&gt; 20, blue =&gt; 30 }
</pre> <h3>char_hash</h3>
<p>Hash reference with short axis names.</p>

<pre>    { r =&gt; 10, g =&gt; 20, b =&gt; 30 }
</pre> <h2>ROUTINES</h2>
<p>This package provides two sets of routines. Thes first is just a lookup of what color space objects are available, what the names are and to retrieve a color space object. The second set consists of 4 routines that can handle a lot of unknowns. The are:</p>

<pre>    1. convert               (RGB -&gt; any)
    2. deconvert             (any -&gt; RGB)
    3. deformat              (extract values)
    3. deformat_partial_hash (deformat hashes with missing axis)
</pre> <h3>space_names</h3>
<p>Returns a list of string values, which are the names of all available color space. See &quot;COLOR-SPACES&quot;.</p> <h3>is_space</h3>
<p>Needs one argument, that supposed to be a color space name. If it is, the result is an 1, otherwise 0 (perlish pseudo boolean).</p> <h3>get_space</h3>
<p>Needs one argument, that supposed to be a color space name. If it is, the result is the according color space object, otherwise undef.</p> <h3>try_get_space</h3>
<p>Same thing but if nothing is provided it returns the default space.</p> <h3>default_space</h3>
<p>Return the color space object of (currently) RGB name space. This name space is special since every color space object provides converters from and to RGB, but the RGB itself has no converter.</p> <h3>convert</h3>
<p>Converts a value vector (first argument) from base space (RGB) into any space mentioned space (second argument - see &quot;COLOR-SPACES&quot;). The values have to be normalized (inside 0..1). If there are outside the acceptable range, there will be clamped, so that the result will also normal. It the third argument is positive the output will also be normal. Arguments four and five are for internal use to omit rounding errors. Its the original values and their color space. So when during the conversion, the method tries to convert into the space of the original, it replaces the values with them.</p>

<pre>    # convert from RGB to  HSL
    my @hsl = Graphics::Toolkit::Color::Space::Hub::convert( [0.1, 0.5, .7], 'HSL' );
</pre> <h3>deconvert</h3>
<p>Converts the result of &quot;deformat&quot; into a RGB value tuple.</p>

<pre>    # convert from HSL to RGB
    my @rgb = Graphics::Toolkit::Color::Space::Hub::deconvert( [0.9, 0.5, 0.5], 'HSL' );
</pre> <h3>deformat</h3>
<p>Extracts the values of a color definition in any space or <i>format</i>. That's why it takes only one argument, a scalar that can be a string, ARRAY ref or HASH ref. The result will be three values. The first is a ARRAY (tuple) with all the unaltered, not clamped and not rounded and not normalized values. The second is the name of the recognized color name space. Thirs is the format name.</p>

<pre>    my ($values, $space) =  Graphics::Toolkit::Color::Space::Hub::deformat( 'ff00a0' );
    # [255, 10 , 0], 'RGB'
    ($values, $space) =  Graphics::Toolkit::Color::Space::Hub::deformat( [255, 10 , 0] ); # same result
</pre> <h3>deformat_partial_hash</h3>
<p>This is a special case of the <i>deformat</i> routine for the <i>hash</i> and <i>char_hash</i> format (see <i>/FORMATS</i>). It can tolerate missing values. The result will also be a tuple (ARRAY) with missing values being undef. Since there is a given search order, a hash with only a <i>hue</i> value will always assume a <i>HSL</i> space. To change that you can provide the space name as a second, optional argument.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Convert::Color</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2023-25 Herbert Breunung.</p>
<p>This program is free software; you can redistribute it and/or modify it under same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Herbert Breunung, &lt;lichtkind@cpan.org&gt;</p>
