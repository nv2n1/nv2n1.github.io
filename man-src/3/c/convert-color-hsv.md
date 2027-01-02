---
title: "Convert::Color::HSV(3)"
name: "convert-color-hsv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-hsv/"
description: "\"Convert::Color::HSV\" – a color value represented as hue/saturation/value"
---

<p>&quot;Convert::Color::HSV&quot; – a color value represented as hue/saturation/value</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::HSV;
   my $red = Convert::Color::HSV-&gt;new( 0, 1, 1 );
   # Can also parse strings
   my $pink = Convert::Color::HSV-&gt;new( '0,0.7,1' );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'hsv:300,1,1' );</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent a color in HSV space, as a set of three floating-point values. Hue is stored as a value in degrees, in the range 0 to 360 (exclusive). Saturation and value are in the range 0 to 1.</p>
<p>This color space may be considered as a cylinder, of height and radius 1. Hue represents the position of the color as the angle around the axis, the saturation the distance from the axis, and the value the height above the base. In this shape, the entire base of the cylinder is pure black, the axis through the centre represents the range of greys, and the circumference of the top of the cylinder contains the pure-saturated color wheel, with a pure white point at its centre.</p>
<p>Because the entire bottom surface of this cylinder contains black, a closely-related color space can be created by reshaping the cylinder into a cone by contracting the base of the cylinder into a point. The radius from the axis is called the chroma (though this is a different definition of &quot;chroma&quot; than that used by CIE).</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::HSV-&gt;new( $hue, $saturation, $value );
</pre>
<p>Returns a new object to represent the set of values given. The hue should be in the range 0 to 360 (exclusive), and saturation and value should be between 0 and 1. Values outside of these ranges will be clamped.</p>

<pre>   $color = Convert::Color::HSV-&gt;new( $string );
</pre>
<p>Parses $string for values, and construct a new object similar to the above three-argument form. The string should be in the form</p>

<pre>   hue,saturation,value
</pre>
<p>containing the three floating-point values in decimal notation.</p> <h2>METHODS</h2> <h3>hue</h3>
<pre>   $h = $color-&gt;hue;
</pre> <h3>saturation</h3>
<pre>   $s = $color-&gt;saturation;
</pre> <h3>value</h3>
<pre>   $v = $color-&gt;value;
</pre>
<p>Accessors for the three components of the color.</p> <h3>chroma</h3>
<pre>   $c = $color-&gt;chroma;
</pre>
<p>Returns the derived property of &quot;chroma&quot;, which maps the color space onto a cone instead of a cylinder. This more closely measures the intuitive concept of how &quot;colorful&quot; the color is than the saturation value and is useful for distance calculations.</p> <h3>hsv</h3>
<pre>   ( $hue, $saturation, $value ) = $color-&gt;hsv;
</pre>
<p>Returns the individual hue, saturation and value components of the color value.</p> <h3>dst_hsv</h3>
<pre>   $measure = $color-&gt;dst_hsv( $other );
</pre>
<p>Returns a measure of the distance between the two colors. This is the Euclidean distance between the two colors as points in the chroma-adjusted cone space.</p> <h3>dst_hsv_cheap</h3>
<pre>   $measure = $color-&gt;dst_hsv_cheap( $other );
</pre>
<p>Returns a measure of the distance between the two colors. This is used in the calculation of &quot;dst_hsv&quot; but since it omits the final square-root and scaling it is cheaper to calculate, for use in cases where only the relative values matter, such as when picking the &quot;best match&quot; out of a set of colors. It ranges between 0 for identical colors and 4 for the distance between complementary pure-saturated colors.</p> <h2>SEE ALSO</h2>
<ul> <li>Convert::Color - color space conversions</li> <li>Convert::Color::RGB - a color value represented as red/green/blue</li> <li>&lt;http://en.wikipedia.org/wiki/HSL_and_HSV&gt; - HSL and HSV on Wikipedia</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
