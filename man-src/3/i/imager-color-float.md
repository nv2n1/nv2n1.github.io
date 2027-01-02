---
title: "Imager::Color::Float(3)"
name: "imager-color-float"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-color-float/"
description: "Imager::Color::Float – Rough floating point sample color handling"
---

<p>Imager::Color::Float – Rough floating point sample color handling</p> <h2>SYNOPSIS</h2>
<pre><code>  $color = Imager::Color-&gt;new($red, $green, $blue);
  $color = Imager::Color-&gt;new($red, $green, $blue, $alpha);
  $color = Imager::Color-&gt;new("#C0C0FF"); # html color specification
  $color-&gt;set($red, $green, $blue);
  $color-&gt;set($red, $green, $blue, $alpha);
  $color-&gt;set("#C0C0FF"); # html color specification
  ($red, $green, $blue, $alpha) = $color-&gt;rgba();
  @hsv = $color-&gt;hsv(); # not implemented but proposed
  my $c8 = $color-&gt;as_8bit;
  $color-&gt;info();</code></pre><h2>DESCRIPTION</h2>
<p>This module handles creating color objects used by Imager. The idea is that in the future this module will be able to handle color space calculations as well.</p>
<p>A floating point Imager color consists of up to four components, each in the range 0.0 to 1.0. Unfortunately the meaning of the components can change depending on the type of image you're dealing with:</p>
<ul> <li>for 3 or 4 channel images the color components are red, green, blue, alpha.</li> <li>for 1 or 2 channel images the color components are gray, alpha, with the other two components ignored.</li>
</ul>
<p>An alpha value of zero is fully transparent, an alpha value of 1.0 is fully opaque.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>This creates a color object to pass to functions that need a color argument.</dd> 
<dt>set</dt> 
<dd>This changes an already defined color. Note that this does not affect any places where the color has been used previously.</dd> 
<dt><b>rgba()</b></dt> 
<dd>This returns the red, green, blue and alpha channels of the color the object contains.</dd> 
<dt>info</dt> 
<dd>Calling info merely dumps the relevant color to the log.</dd> 
<dt>red</dt> 
 
<dt>green</dt> 
 
<dt>blue</dt> 
 
<dt>alpha</dt> 
<dd>Returns the respective component as a floating point value typically from 0 to 1.0.</dd> 
<dt>as_8bit</dt> 
<dd>Returns the color as the roughly equivalent 8-bit Imager::Color object. Samples below zero or above 1.0 are clipped.</dd> 
<dt>as_css_rgb</dt> 
<dd>Formats the color as a CSS <b>rgb()</b> style color. If the color is closely representable as byte style syntax, eg rgb(255, 128, 128), it will be returned in that form, otherwise the samples are formatted as percentages with up to 2 decimal places.</dd>
</dl> <h3>Setting colors</h3>
<p>The <b>new()</b> and <b>set()</b> methods can accept the following parameters:</p>
<ul> <li>an Imager::Color::Float object</li> <li>an Imager::Color object, the ranges of samples are translated from 0...255 to 0.0...1.0.</li> <li>3 values, treated as red, green, blue</li> <li>4 values, treated as red, green, blue, alpha</li> <li>an 8 character hex color, optionally preceded by &quot;#&quot;.</li> <li>a 6 character hex color, optionally preceded by &quot;#&quot;.</li> <li>a CSS <b>rgb()</b> color, based on CSS Color 4. The &quot;none&quot; keyword is not supported and numbers must be simple decimals without exponents. eg.  <pre>  rgb(50% 50% 100%)
  rgb(0, 0, 255)
  rgb(0.5 0.5 1.0 / 0.8)
  rgb(50%, 50%, 100%, 80%)
    </pre> <p>This accepts some colors not accepted by the CSS <b>rgb()</b> specification, this may change.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Arnar M. Hrafnkelsson, addi@umich.edu And a great deal of help from others - see the &quot;README&quot; for a complete list.</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3), Imager::Color.</p>
<p>http://imager.perl.org/</p>
