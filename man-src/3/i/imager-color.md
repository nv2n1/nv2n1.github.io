---
title: "Imager::Color(3)"
name: "imager-color"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-color/"
description: "Imager::Color – Color handling for Imager."
---

<p>Imager::Color – Color handling for Imager.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  $color = Imager::Color-&gt;new($red, $green, $blue);
  $color = Imager::Color-&gt;new($red, $green, $blue, $alpha);
  $color = Imager::Color-&gt;new("#C0C0FF"); # html color specification
  $color-&gt;set($red, $green, $blue);
  $color-&gt;set($red, $green, $blue, $alpha);
  $color-&gt;set("#C0C0FF"); # html color specification
  ($red, $green, $blue, $alpha) = $color-&gt;rgba();
  @hsv = $color-&gt;hsv();
  $color-&gt;info();
  if ($color-&gt;equals(other=&gt;$other_color)) {
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module handles creating color objects used by Imager. The idea is that in the future this module will be able to handle color space calculations as well.</p>
<p>An Imager color consists of up to four components, each in the range 0 to 255. Unfortunately the meaning of the components can change depending on the type of image you're dealing with:</p>
<ul> <li>for 3 or 4 channel images the color components are red, green, blue, alpha.</li> <li>for 1 or 2 channel images the color components are gray, alpha, with the other two components ignored.</li>
</ul>
<p>An alpha value of zero is fully transparent, an alpha value of 255 is fully opaque.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>This creates a color object to pass to functions that need a color argument.</dd> 
<dt>set</dt> 
<dd>This changes an already defined color. Note that this does not affect any places where the color has been used previously.</dd> 
<dt><b>rgba()</b></dt> 
<dd>This returns the red, green, blue and alpha channels of the color the object contains.</dd> 
<dt>info</dt> 
<dd>Calling info merely dumps the relevant color to the log.</dd> 
<dt>equals(other=&gt;$other_color)</dt> 
 
<dt>equals(other=&gt;$other_color, ignore_alpha=&gt;1)</dt> 
<dd>Compares $self and color $other_color returning true if the color components are the same. <p>Compares all four channels unless &quot;ignore_alpha&quot; is set. If &quot;ignore_alpha&quot; is set only the first three channels are compared.</p> </dd>
</dl>
<p>You can specify colors in several different ways, you can just supply simple values:</p>
<ul> <li>an Imager::Color object</li> <li>an Imager::Color::Float object, the ranges of samples are translated from 0.0...1.0 to 0...255.</li> <li>simple numeric parameters - if you supply 3 or 4 numeric arguments, you get a color made up of those RGB (and possibly A) components.</li> <li>a six hex digit web color, either &quot;RRGGBB&quot; or &quot;#RRGGBB&quot;</li> <li>an eight hex digit web color, either &quot;RRGGBBAA&quot; or &quot;#RRGGBBAA&quot;.</li> <li>a CSS <b>rgb()</b> color, based on CSS Color 4. The &quot;none&quot; keyword is not supported and numbers must be simple decimals without exponents. eg.  <pre>  rgb(50% 50% 100%)
  rgb(0, 0, 255)
  rgb(0.5 0.5 1.0 / 0.8)
  rgb(50%, 50%, 100%, 80%)
    </pre> <p>Samples from percentages or decimals are rounded up per CSS Color 3 and 4.</p> <p>This accepts some colors not accepted by the CSS <b>rgb()</b> specification, this may change.</p> </li> <li>a 3 hex digit web color, &quot;#RGB&quot; - a value of F becomes 255.</li> <li>a color name, from whichever of the gimp &quot;Named_Colors&quot; file or X &quot;rgb.txt&quot; is found first. The same as using the &quot;name&quot; keyword.</li>
</ul>
<p>You can supply named parameters:</p>
<ul> <li>'red', 'green' and 'blue', optionally shortened to 'r', 'g' and 'b'. The color components in the range 0 to 255.  <pre> # all of the following are equivalent
 my $c1 = Imager::Color-&gt;new(red=&gt;100, blue=&gt;255, green=&gt;0);
 my $c2 = Imager::Color-&gt;new(r=&gt;100, b=&gt;255, g=&gt;0);
 my $c3 = Imager::Color-&gt;new(r=&gt;100, blue=&gt;255, g=&gt;0);
    </pre> </li> <li>&quot;hue&quot;, &quot;saturation&quot; and &quot;value&quot;, optionally shortened to &quot;h&quot;, &quot;s&quot; and &quot;v&quot;, to specify a HSV color. 0 &lt;= hue &lt; 360, 0 &lt;= s &lt;= 1 and 0 &lt;= v &lt;= 1.  <pre>  # the same as RGB(127,255,127)
  my $c1 = Imager::Color-&gt;new(hue=&gt;120, v=&gt;1, s=&gt;0.5);
  my $c1 = Imager::Color-&gt;new(hue=&gt;120, value=&gt;1, saturation=&gt;0.5);
    </pre> </li> <li>&quot;web&quot;, which can specify a 6 or 3 hex digit web color, in any of the forms &quot;#RRGGBB&quot;, &quot;#RGB&quot;, &quot;RRGGBB&quot; or &quot;RGB&quot;.  <pre>  my $c1 = Imager::Color-&gt;new(web=&gt;'#FFC0C0'); # pale red
    </pre> </li> <li>&quot;gray&quot; or &quot;grey&quot; which specifies a single channel, from 0 to 255.  <pre>  # exactly the same
  my $c1 = Imager::Color-&gt;new(gray=&gt;128);
  my $c1 = Imager::Color-&gt;new(grey=&gt;128);
    </pre> </li> <li>&quot;rgb&quot; which takes a 3 member arrayref, containing each of the red, green and blue values.  <pre>  # the same
  my $c1 = Imager::Color-&gt;new(rgb=&gt;[255, 100, 0]);
  my $c1 = Imager::Color-&gt;new(r=&gt;255, g=&gt;100, b=&gt;0);
    </pre> </li> <li>&quot;hsv&quot; which takes a 3 member arrayref, containing each of hue, saturation and value.  <pre>  # the same
  my $c1 = Imager::Color-&gt;new(hsv=&gt;[120, 0.5, 1]);
  my $c1 = Imager::Color-&gt;new(hue=&gt;120, v=&gt;1, s=&gt;0.5);
    </pre> </li> <li>&quot;gimp&quot; which specifies a color from a GIMP palette file. You can specify the file name of the palette file with the 'palette' parameter, or let Imager::Color look in various places, typically &quot;$HOME/gimp-1.x/palettes/Named_Colors&quot; with and without the version number, and in &quot;/usr/share/gimp/palettes/&quot;. The palette file must have color names.  <pre>  my $c1 = Imager::Color-&gt;new(gimp=&gt;'snow');
  my $c1 = Imager::Color-&gt;new(gimp=&gt;'snow', palette=&gt;'testimg/test_gimp_pal);
    </pre> </li> <li>&quot;xname&quot; which specifies a color from an X11 &quot;rgb.txt&quot; file. You can specify the file name of the &quot;rgb.txt&quot; file with the &quot;palette&quot; parameter, or let Imager::Color look in various places, typically &quot;/usr/lib/X11/rgb.txt&quot;.  <pre>  my $c1 = Imager::Color-&gt;new(xname=&gt;'blue') # usually RGB(0, 0, 255)
    </pre> </li> <li>&quot;builtin&quot; which specifies a color from the built-in color table in Imager::Color::Table. The colors in this module are the same as the default X11 &quot;rgb.txt&quot; file.  <pre>  my $c1 = Imager::Color-&gt;new(builtin=&gt;'black') # always RGB(0, 0, 0)
    </pre> </li> <li>&quot;name&quot; which specifies a name from either a GIMP palette, an X &quot;rgb.txt&quot; file or the built-in color table, whichever is found first.</li> <li>'channel0', 'channel1', etc, each of which specifies a single channel. These can be abbreviated to 'c0', 'c1' etc.</li> <li>'channels' which takes an arrayref of the channel values.</li>
</ul>
<p>Optionally you can add an alpha channel to a color with the 'alpha' or 'a' parameter.</p>
<p>These color specifications can be used for both constructing new colors with the <b>new()</b> method and modifying existing colors with the <b>set()</b> method.</p> <h2>METHODS</h2>
<dl> 
<dt><b>hsv()</b></dt> 
<dd> <pre>    my($h, $s, $v, $alpha) = $color-&gt;hsv();
    </pre> <p>Returns the color as a Hue/Saturation/Value/Alpha tuple.</p> </dd> 
<dt>red</dt> 
 
<dt>green</dt> 
 
<dt>blue</dt> 
 
<dt>alpha</dt> 
<dd>Returns the respective component as an integer from 0 to 255.</dd> 
<dt>as_float</dt> 
<dd>Returns the color as a Imager::Color::Float object.</dd> 
<dt>as_css_rgb</dt> 
<dd>Returns the color as a CSS <b>rgb()</b> format color. This is always returned in the byte form, eg. rgb(255 128 64). <p>If the alpha is not full coverage (255) it will be rounded if the result of converting the color back to an 8 bit color would return the same alpha, eg. if the color alpha is 128, it will be formatted as 0.5, not as the more precise 50.2%.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Arnar M. Hrafnkelsson, addi@umich.edu And a great deal of help from others - see the &quot;README&quot; for a complete list.</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3), Imager::Color http://imager.perl.org/</p>
