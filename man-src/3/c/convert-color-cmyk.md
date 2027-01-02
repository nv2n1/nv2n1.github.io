---
title: "Convert::Color::CMYK(3)"
name: "convert-color-cmyk"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color-cmyk/"
description: "\"Convert::Color::CMYK\" – a color value represented as cyan/magenta/yellow/key"
---

<p>&quot;Convert::Color::CMYK&quot; – a color value represented as cyan/magenta/yellow/key</p> <h2>SYNOPSIS</h2>
<p>Directly:</p><pre><code>   use Convert::Color::CMYK;
   my $red = Convert::Color::CMYK-&gt;new( 0, 1, 1, 0 );
   # Can also parse strings
   my $pink = Convert::Color::CMYK-&gt;new( '0,0.3,0.3,0' );</code></pre><p>Via Convert::Color:</p><pre><code>   use Convert::Color;
   my $cyan = Convert::Color-&gt;new( 'cmyk:1,0,0,0' );</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class represent a color in CMYK space, as a set of four floating-point values in the range 0 to 1.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color::CMYK-&gt;new( $cyan, $magenta, $yellow, $key );
</pre>
<p>Returns a new object to represent the set of values given. These values should be floating-point numbers between 0 and 1. Values outside of this range will be clamped.</p>

<pre>   $color = Convert::Color::CMYK-&gt;new( $string );
</pre>
<p>Parses $string for values, and construct a new object similar to the above three-argument form. The string should be in the form</p>

<pre>   cyan,magenta,yellow,key
</pre>
<p>containing the three floating-point values in decimal notation.</p> <h2>METHODS</h2> <h3>cyan</h3>
<pre>   $c = $color-&gt;cyan;
</pre> <h3>magenta</h3>
<pre>   $m = $color-&gt;magenta;
</pre> <h3>yellow</h3>
<pre>   $y = $color-&gt;yellow;
</pre> <h3>key</h3>
<pre>   $k = $color-&gt;key;
</pre>
<p>Accessors for the four components of the color.</p> <h3>black</h3>
<pre>   $k = $color-&gt;black;
</pre>
<p>An alias to &quot;key&quot;</p> <h3>cmyk</h3>
<pre>   ( $cyan, $magenta, $yellow, $key ) = $color-&gt;cmyk;
</pre>
<p>Returns the individual cyan, magenta, yellow and key components of the color value.</p> <h2>SEE ALSO</h2>
<ul> <li>Convert::Color - color space conversions</li> <li>Convert::Color::CMY - a color value represented as cyan/magenta/yellow</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
