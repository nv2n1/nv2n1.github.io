---
title: "Convert::Color::HSL(3)"
name: "convert-color-hsl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-hsl/"
description: "\"Convert::Color::HSL\" – a color value represented as hue/saturation/lightness"
---

<p>&quot;Convert::Color::HSL&quot; – a color value represented as hue/saturation/lightness</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::HSL;
   my $red = Convert::Color::HSL-&gt;new( 0, 1, 0.5 );
   # Can also parse strings
   my $pink = Convert::Color::HSL-&gt;new( '0,1,0.8' );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'hsl:300,1,0.5' );</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent a color in HSL space, as a set of three floating-point values. Hue is stored as a value in degrees, in the range 0 to 360 (exclusive). Saturation and lightness are in the range 0 to 1.</p>
<p>This color space may be considered as a cylinder, of height and radius 1. Hue represents the position of the color as the angle around the axis, the saturation as the distance from the axis, and the lightness the height above the base. In this shape, the entire base of the cylinder is pure black, the axis through the centre represents the range of greys, and the entire top of the cylinder is pure white. The circumference of the circular cross-section midway along the axis contains the pure-saturated color wheel.</p>
<p>Because both surfaces of this cylinder contain pure black or white discs, a closely-related color space can be created by reshaping the cylinder into a bi-cone such that the top and bottom of the cylinder become single points. The radius from the axis of this shape is called the chroma (though this is a different definition of &quot;chroma&quot; than that used by CIE).</p>
<p>While the components of this space are called Hue-Chroma-Lightness, it should not be confused with the similarly-named Hue-Chroma-Luminance (HCL) space.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::HSL-&gt;new( $hue, $saturation, $lightness );
</pre>
<p>Returns a new object to represent the set of values given. The hue should be in the range 0 to 360 (exclusive), and saturation and lightness should be between 0 and 1. Values outside of these ranges will be clamped.</p>

<pre>   $color = Convert::Color::HSL-&gt;new( $string );
</pre>
<p>Parses $string for values, and construct a new object similar to the above three-argument form. The string should be in the form</p>

<pre>   hue,saturation,lightnes
</pre>
<p>containing the three floating-point values in decimal notation.</p> <h2>METHODS</h2> <h3>hue</h3>
<pre>   $h = $color-&gt;hue;
</pre> <h3>saturation</h3>
<pre>   $s = $color-&gt;saturation;
</pre> <h3>lightness</h3>
<pre>   $v = $color-&gt;lightness;
</pre>
<p>Accessors for the three components of the color.</p> <h3>chroma</h3>
<pre>   $c = $color-&gt;chroma;
</pre>
<p>Returns the derived property of &quot;chroma&quot;, which maps the color space onto a bicone instead of a cylinder. This more closely measures the intuitive concept of how &quot;colorful&quot; the color is than the saturation value and is useful for distance calculations.</p> <h3>hsl</h3>
<pre>   ( $hue, $saturation, $lightness ) = $color-&gt;hsl;
</pre>
<p>Returns the individual hue, saturation and lightness components of the color value.</p> <h3>dst_hsl</h3>
<pre>   $measure = $color-&gt;dst_hsl( $other );
</pre>
<p>Returns a measure of the distance between the two colors. This is the Euclidean distance between the two colors as points in the chroma-adjusted cone space.</p> <h3>dst_hsl_cheap</h3>
<pre>   $measure = $color-&gt;dst_hsl_cheap( $other );
</pre>
<p>Returns a measure of the distance between the two colors. This is used in the calculation of &quot;dst_hsl&quot; but since it omits the final square-root and scaling it is cheaper to calculate, for use in cases where only the relative values matter, such as when picking the &quot;best match&quot; out of a set of colors. It ranges between 0 for identical colors and 4 for the distance between complementary pure-saturated colors.</p> <h2>SEE ALSO</h2>
<ul> <li>Convert::Color - color space conversions</li> <li>Convert::Color::RGB - a color value represented as red/green/blue</li> <li>&lt;http://en.wikipedia.org/wiki/HSL_and_HSV&gt; - HSL and HSV on Wikipedia</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
