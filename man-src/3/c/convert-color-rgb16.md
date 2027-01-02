---
title: "Convert::Color::RGB16(3)"
name: "convert-color-rgb16"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-rgb16/"
description: "\"Convert::Color::RGB16\" – a color value represented as red/green/blue in 16-bit integers"
---

<p>&quot;Convert::Color::RGB16&quot; – a color value represented as red/green/blue in 16-bit integers</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::RGB16;
   my $red = Convert::Color::RGB16-&gt;new( 65535, 0, 0 );
   # Can also parse strings
   my $pink = Convert::Color::RGB16-&gt;new( '65535,49152,49152' );
   # or
   $pink = Convert::Color::RGB16-&gt;new( 'ffffc000c000' );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'rgb16:0,65535,65535' );</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent a color in RGB space, as a set of three integer values in the range 0 to 65535; i.e. as 16 bits.</p>
<p>For representations using floating point values, see Convert::Color::RGB. For representations using 8-bit integers, see Convert::Color::RGB8.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::RGB16-&gt;new( $red, $green, $blue );
</pre>
<p>Returns a new object to represent the set of values given. These values should be integers between 0 and 65535. Values outside of this range will be clamped.</p>

<pre>   $color = Convert::Color::RGB16-&gt;new( $string );
</pre>
<p>Parses $string for values, and construct a new object similar to the above three-argument form. The string should be in the form</p>

<pre>   red,green,blue
</pre>
<p>containing the three integer values in decimal notation. It can also be given in the form of a hex encoded string, such as would be returned by the &quot;rgb16_hex&quot; method:</p>

<pre>   rrrrggggbbbb
</pre> <h2>METHODS</h2> <h3>red</h3>
<pre>   $r = $color-&gt;red;
</pre> <h3>green</h3>
<pre>   $g = $color-&gt;green;
</pre> <h3>blue</h3>
<pre>   $b = $color-&gt;blue;
</pre>
<p>Accessors for the three components of the color.</p> <h3>rgb16</h3>
<pre>   ( $red, $green, $blue ) = $color-&gt;rgb16;
</pre>
<p>Returns the individual red, green and blue color components of the color value in RGB16 space.</p> <h3>hex</h3>
<pre>   $str = $color-&gt;hex;
</pre>
<p>Returns a string representation of the color components in the RGB16 space, in a convenient &quot;RRRRGGGGBBBB&quot; hex string.</p> <h3>alpha_blend</h3>
<pre>   $mix = $color-&gt;alpha_blend( $other, [ $alpha ] );
</pre>
<p>Return a new color which is a blended combination of the two passed into it. The optional $alpha parameter defines the mix ratio between the two colors, defaulting to 0.5 if not defined. Values closer to 0 will blend more of $color, closer to 1 will blend more of $other.</p> <h3>alpha16_blend</h3>
<pre>   $mix = $color-&gt;alpha16_blend( $other, [ $alpha ] );
</pre>
<p>Similar to &quot;alpha_blend&quot; but works with integer arithmetic. $alpha should be an integer in the range 0 to 65535.</p> <h3>dst_rgb16</h3>
<pre>   $measure = $color-&gt;dst_rgb16( $other );
</pre>
<p>Return a measure of the distance between the two colors. This is the unweighted Euclidean distance of the three color components. Two identical colors will have a measure of 0, pure black and pure white have a distance of 1, and all others will lie somewhere inbetween.</p> <h3>dst_rgb16_cheap</h3>
<pre>   $measure = $color-&gt;dst_rgb16_cheap( $other );
</pre>
<p>Return a measure of the distance between the two colors. This is the sum of the squares of the differences of each of the color components. This is part of the value used to calculate &quot;dst_rgb16&quot;, but since it involves no square root it will be cheaper to calculate, for use in cases where only the relative values matter, such as when picking the &quot;best match&quot; out of a set of colors. It ranges between 0 for identical colours and 3*(65535^2) for the distance between pure black and pure white.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Convert::Color - color space conversions</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
