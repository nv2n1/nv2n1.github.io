---
title: "Convert::Color::RGB(3)"
name: "convert-color-rgb"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-rgb/"
description: "\"Convert::Color::RGB\" – a color value represented as red/green/blue"
---

<p>&quot;Convert::Color::RGB&quot; – a color value represented as red/green/blue</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::RGB;
   my $red = Convert::Color::RGB-&gt;new( 1, 0, 0 );
   # Can also parse strings
   my $pink = Convert::Color::RGB-&gt;new( '1,0.7,0.7' );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'rgb:0,1,1' );</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent a color in RGB space, as a set of three floating-point values in the range 0 to 1.</p>
<p>For representations using 8- or 16-bit integers, see Convert::Color::RGB8 and Convert::Color::RGB16.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::RGB-&gt;new( $red, $green, $blue );
</pre>
<p>Returns a new object to represent the set of values given. These values should be floating-point numbers between 0 and 1. Values outside of this range will be clamped.</p>

<pre>   $color = Convert::Color::RGB-&gt;new( $string );
</pre>
<p>Parses $string for values, and construct a new object similar to the above three-argument form. The string should be in the form</p>

<pre>   red,green,blue
</pre>
<p>containing the three floating-point values in decimal notation.</p> <h2>METHODS</h2> <h3>red</h3>
<pre>   $r = $color-&gt;red;
</pre> <h3>green</h3>
<pre>   $g = $color-&gt;green;
</pre> <h3>blue</h3>
<pre>   $b = $color-&gt;blue;
</pre>
<p>Accessors for the three components of the color.</p> <h3>rgb</h3>
<pre>   ( $red, $green, $blue ) = $color-&gt;rgb;
</pre>
<p>Returns the individual red, green and blue color components of the color value.</p> <h3>alpha_blend</h3>
<pre>   $mix = $color-&gt;alpha_blend( $other, [ $alpha ] );
</pre>
<p>Return a new color which is a blended combination of the two passed into it. The optional $alpha parameter defines the mix ratio between the two colors, defaulting to 0.5 if not defined. Values closer to 0 will blend more of $color, closer to 1 will blend more of $other.</p> <h3>dst_rgb</h3>
<pre>   $measure = $color-&gt;dst_rgb( $other );
</pre>
<p>Return a measure of the distance between the two colors. This is the unweighted Euclidean distance of the three color components. Two identical colors will have a measure of 0, pure black and pure white have a distance of 1, and all others will lie somewhere inbetween.</p> <h3>dst_rgb_cheap</h3>
<pre>   $measure = $color-&gt;dst_rgb_cheap( $other );
</pre>
<p>Return a measure of the distance between the two colors. This is the sum of the squares of the differences of each of the color components. This is part of the value used to calculate &quot;dst_rgb&quot;, but since it involves no square root it will be cheaper to calculate, for use in cases where only the relative values matter, such as when picking the &quot;best match&quot; out of a set of colors. It ranges between 0 for identical colours and 3 for the distance between pure black and pure white.</p> <h2>EXAMPLES</h2> <h3>Generating Gradients</h3>
<p>The &quot;alpha_blend&quot; method can be used to generate a smooth gradient between two colours.</p>

<pre>   use Convert::Color;
   my $blue = Convert::Color-&gt;new(&quot;vga:blue&quot;);
   my $cyan = Convert::Color-&gt;new(&quot;vga:cyan&quot;);
   say $blue-&gt;alpha_blend( $cyan, $_/10 )-&gt;as_rgb8-&gt;hex for 0 .. 10
</pre> <h2>SEE ALSO</h2>
<ul> <li>Convert::Color - color space conversions</li> <li>Convert::Color::HSV - a color value represented as hue/saturation/value</li> <li>Convert::Color::HSL - a color value represented as hue/saturation/lightness</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
