---
title: "Convert::Color::CMY(3)"
name: "convert-color-cmy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-cmy/"
description: "\"Convert::Color::CMY\" – a color value represented as cyan/magenta/yellow"
---

<p>&quot;Convert::Color::CMY&quot; – a color value represented as cyan/magenta/yellow</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::CMY;
   my $red = Convert::Color::CMY-&gt;new( 0, 1, 1 );
   # Can also parse strings
   my $pink = Convert::Color::CMY-&gt;new( '0,0.3,0.3' );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'cmy:1,0,0' );</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent a color in CMY space, as a set of three floating-point values in the range 0 to 1.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::CMY-&gt;new( $cyan, $magenta, $yellow );
</pre>
<p>Returns a new object to represent the set of values given. These values should be floating-point numbers between 0 and 1. Values outside of this range will be clamped.</p>

<pre>   $color = Convert::Color::CMY-&gt;new( $string );
</pre>
<p>Parses $string for values, and construct a new object similar to the above three-argument form. The string should be in the form</p>

<pre>   cyan,magenta,yellow
</pre>
<p>containing the three floating-point values in decimal notation.</p> <h2>METHODS</h2> <h3>cyan</h3>
<pre>   $c = $color-&gt;cyan;
</pre> <h3>magenta</h3>
<pre>   $m = $color-&gt;magenta;
</pre> <h3>yellow</h3>
<pre>   $y = $color-&gt;yellow;
</pre>
<p>Accessors for the three components of the color.</p> <h3>cmy</h3>
<pre>   ( $cyan, $magenta, $yellow ) = $color-&gt;cmy;
</pre>
<p>Returns the individual cyan, magenta and yellow color components of the color value.</p> <h2>SEE ALSO</h2>
<ul> <li>Convert::Color - color space conversions</li> <li>Convert::Color::RGB - a color value represented as red/green/blue</li> <li>Convert::Color::CMYK - a color value represented as cyan/magenta/yellow/key</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
