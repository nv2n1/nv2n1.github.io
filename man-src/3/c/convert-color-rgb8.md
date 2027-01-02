---
title: "Convert::Color::RGB8(3)"
name: "convert-color-rgb8"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-rgb8/"
description: "\"Convert::Color::RGB8\" – a color value represented as red/green/blue in 8-bit integers"
---

<p>&quot;Convert::Color::RGB8&quot; – a color value represented as red/green/blue in 8-bit integers</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::RGB8;
   my $red = Convert::Color::RGB8-&gt;new( 255, 0, 0 );
   # Can also parse strings
   my $pink = Convert::Color::RGB8-&gt;new( '255,192,192' );
   # or
   $pink = Convert::Color::RGB8-&gt;new( 'ffc0c0' );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'rgb8:0,255,255' );</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent a color in RGB space, as a set of three integer values in the range 0 to 255; i.e. as 8 bits.</p>
<p>For representations using floating point values, see Convert::Color::RGB. For representations using 16-bit integers, see Convert::Color::RGB16.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::RGB8-&gt;new( $red, $green, $blue );
</pre>
<p>Returns a new object to represent the set of values given. These values should be integers between 0 and 255. Values outside of this range will be clamped.</p>

<pre>   $color = Convert::Color::RGB8-&gt;new( $string );
</pre>
<p>Parses $string for values, and construct a new object similar to the above three-argument form. The string should be in the form</p>

<pre>   red,green,blue
</pre>
<p>containing the three integer values in decimal notation. It can also be given in the form of a hex encoded string, such as would be returned by the &quot;rgb8_hex&quot; method:</p>

<pre>   rrggbb
</pre> <h2>METHODS</h2> <h3>red</h3>
<pre>   $r = $color-&gt;red;
</pre> <h3>green</h3>
<pre>   $g = $color-&gt;green;
</pre> <h3>blue</h3>
<pre>   $b = $color-&gt;blue;
</pre>
<p>Accessors for the three components of the color.</p> <h3>rgb8</h3>
<pre>   ( $red, $green, $blue ) = $color-&gt;rgb8;
</pre>
<p>Returns the individual red, green and blue color components of the color value in RGB8 space.</p> <h3>hex</h3>
<pre>   $str = $color-&gt;hex;
</pre>
<p>Returns a string representation of the color components in the RGB8 space, in a convenient &quot;RRGGBB&quot; hex string, likely to be useful HTML, or other similar places.</p> <h3>alpha_blend</h3>
<pre>   $mix = $color-&gt;alpha_blend( $other, [ $alpha ] );
</pre>
<p>Return a new color which is a blended combination of the two passed into it. The optional $alpha parameter defines the mix ratio between the two colors, defaulting to 0.5 if not defined. Values closer to 0 will blend more of $color, closer to 1 will blend more of $other.</p> <h3>alpha8_blend</h3>
<pre>   $mix = $color-&gt;alpha8_blend( $other, [ $alpha ] );
</pre>
<p>Similar to &quot;alpha_blend&quot; but works with integer arithmetic. $alpha should be an integer in the range 0 to 255.</p> <h3>dst_rgb8</h3>
<pre>   $measure = $color-&gt;dst_rgb8( $other );
</pre>
<p>Return a measure of the distance between the two colors. This is the unweighted Euclidean distance of the three color components. Two identical colors will have a measure of 0, pure black and pure white have a distance of 1, and all others will lie somewhere inbetween.</p> <h3>dst_rgb8_cheap</h3>
<pre>   $measure = $color-&gt;dst_rgb8_cheap( $other );
</pre>
<p>Return a measure of the distance between the two colors. This is the sum of the squares of the differences of each of the color components. This is part of the value used to calculate &quot;dst_rgb8&quot;, but since it involves no square root it will be cheaper to calculate, for use in cases where only the relative values matter, such as when picking the &quot;best match&quot; out of a set of colors. It ranges between 0 for identical colours and 3*(255^2) for the distance between pure black and pure white.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Convert::Color - color space conversions</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
