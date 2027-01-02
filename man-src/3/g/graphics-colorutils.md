---
title: "Graphics::ColorUtils(3)"
name: "graphics-colorutils"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-colorutils/"
description: "Graphics::ColorUtils – Easy-to-use color space conversions and more."
---

<p>Graphics::ColorUtils – Easy-to-use color space conversions and more.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::ColorUtils;
  ( $y, $i, $q ) = rgb2yiq( $r, $g, $b );
  ( $r, $g, $b ) = yiq2rgb( $y, $i, $q );
  $hex_string    = yiq2rgb( $y, $i, $q );
  ( $c, $m, $y ) = rgb2cmy( $r, $g, $b );
  ( $r, $g, $b ) = cmy2rgb( $c, $m, $y );
  $hex_string    = cmy2rgb( $c, $m, $y );
  ( $h, $l, $s ) = rgb2hls( $r, $g, $b );
  ( $r, $g, $b ) = hls2rgb( $h, $l, $s );
  $hex_string    = hls2rgb( $h, $l, $s );
  ( $h, $s, $v ) = rgb2hsv( $r, $g, $b );
  ( $r, $g, $b ) = hsv2rgb( $h, $s, $v );
  $hex_string    = hsv2rgb( $h, $s, $v );
  # -----
  use Graphics::ColorUtils qw( :gradients );
  ( $r, $g, $b ) = grad2rgb( $name, $f );  # where 0.0 &lt;= $f &lt; 1.0
  $hex_string    = grad2rgb( $name, $f );
  %color_count_for_gradient_name = available_gradients();
  $array_ref_of_rgb_triples      = gradient( $name );
  $array_ref_old_grad            = register_gradient( $name, $array_ref_of_rgb_triples ); 
  # -----
  use Graphics::ColorUtils qw( :names );
  ( $r, $g, $b ) = name2rgb( $name );
  $hex_string    = name2rgb( $name );
  $hash_ref_rgb_triples_for_name = available_names();
  ( $old_r, $old_g, $old_b )     = register_name( $name, $r, $g, $b );
  $old_hex_string                = register_name( $name, $r, $g, $b );
  $default_ns                    = get_default_namespace();
  $old_ns                        = set_default_namespace( $new_ns );</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides some utility functions to handle colors and color space conversions.</p>
<p>The interface has been kept simple, so that most functions can be called &quot;inline&quot; when making calls to graphics libraries such as GD, Tk, or when generating HTML/CSS. (E.g. for GD: &quot;$c = $img-&gt;colorAllocate( hsv2rgb( 270, 0.5, 0.3 ) );&quot;.)</p>
<p>Features:</p>
<dl> 
<dt>Color Space Conversions</dt> 
<dd>Color space conversions, in particular between the &quot;intuitive&quot; color spaces HSV (Hue/Saturation/Value) and HLS (Hue/Lightness/Saturation) to and from RGB (Red/Green/Blue).</dd> 
<dt>Color Lookup</dt> 
<dd>Color lookup by name for three standard sets of colors: WWW/CSS, SVG, and X11.</dd> 
<dt>Color Gradients</dt> 
<dd>Management of color gradients, which can be indexed by a floating point number in the range 0..1. (Mostly intended for false-color data visualization.)</dd>
</dl> <h2>CONVENTIONS</h2>
<p>Legal values:</p>

<pre>  Y, I, Q: 0..1
  C, M, Y: 0..1
  R, G, B: 0..255 (may be float on input, guaranteed int on output)
  H:       0..360 (red=0-&gt;yellow-&gt;green=120-&gt;cyan-&gt;blue=240-&gt;magenta steps of 60)
  S, V:    0..1
  L, S:    0..1
</pre>
<p>All &quot;...2rgb&quot; functions return a three-element array in list context, and a string formatted according to &quot;#%02x%02x%02x&quot; (e.g. '#ff3a18') in scalar context.</p> <h2>METHODS</h2> <h3>Color Space Conversions</h3>
<dl> 
<dt>YIQ</dt> 
<dd>&quot;rgb2yiq( $r, $g, $b )&quot; and &quot;yiq2rgb( $y, $i, $q)&quot;</dd> 
<dt>CMY</dt> 
<dd>&quot;rgb2cmy( $r, $g, $b )&quot; and &quot;cmy2rgb( $c, $m, $y)&quot;</dd> 
<dt>HSV</dt> 
<dd>&quot;rgb2hsv( $r, $g, $b )&quot; and &quot;hsv2rgb( $h, $s, $v)&quot;</dd> 
<dt>HLS</dt> 
<dd>&quot;rgb2hls( $r, $g, $b )&quot; and &quot;hls2rgb( $h, $l, $s)&quot;</dd>
</dl>
<p>All these methods take a triple of values and return a triple of converted values. However, <b>in scalar context</b> the &quot;...2rgb&quot; methods return a string formatted according to &quot;#%02x%02x%02x&quot; (e.g. '#ff3a18'). This format is appropriate e.g. for calls to Tk routines: &quot;$mw-&gt;widget( -color =&quot; hls2rgb( 180, 0.2, 0.1 ) );&gt;, etc.</p> <h3>Color Names</h3>
<p>Names can be arbitrary strings. If names contain a colon (':'), the part of the name before the colon is considered a &quot;namespace&quot; specification. Namespaces allow to have multiple color values corresponding to the same name and to control the priority in which those values will be retrieved.</p>
<dl> 
<dt>&quot;name2rgb( $name )&quot;</dt> 
<dd>Returns a triple &quot;( $r, $g, $b )&quot; in list context or a a hex-string in scalar context if the name has been found, &quot;undef&quot; otherwise. <p>The name is normalized before lookup is attempted. Normalization consists of: lowercasing and elimination of whitespace. Also, &quot;gray&quot; is replaced with &quot;grey&quot;.</p> <p>If the name is prefixed with a namespace (separated by colon a ':'), only this namespace is searched. If no namespace is specified, then the lookup occurs first in the global namespace, then in the default namespace.</p> </dd> 
<dt>&quot;available_names()&quot;</dt> 
<dd>Returns a reference to a hash, the keys of which are the color names, and the values are references to three-element arrays of RGB values.</dd> 
<dt>&quot;register_name( $name, $r, $g, $b )&quot;</dt> 
<dd>Takes a name and an RGB triple. Stores the triple for the given name. The name will be normalized (lowercased, whitespace eliminated, 'gray' replaced by 'grey') before assignment is made. <p>If the name is not prefixed by a namespace, the color will be entered into the global namespace.</p> <p>Returns the old value for the name, if the name already exists, &quot;undef&quot; otherwise.</p> </dd> 
<dt>&quot;get_default_namespace()&quot;</dt> 
<dd>Returns the current value of the default namespace. Note that the empty string '' corresponds to the <i>global</i> namespace.</dd> 
<dt>&quot;set_default_namespace()&quot;</dt> 
<dd>Sets the default namespace. Returns the previous value. <p>Giving an empty string as argument makes the global namespace the default. Note that the global namespace is initially <i>empty</i>.</p> <p>(On startup, the default namespace is 'x11'.)</p> </dd>
</dl> <h3>Color Gradients</h3>
<dl> 
<dt>&quot;grad2rgb( $name, $f )&quot;</dt> 
<dd>Given the name of a gradient and a floating point number between 0 and 1, returns the color (as RGB triple or formatted hex-string) corresponding to the position in the gradient given by $f. Returns &quot;undef&quot; when gradient not found or $f outside valid range.</dd> 
<dt>&quot;available_gradients()&quot;</dt> 
<dd>Returns a hash, the keys of which are the names of the known gradients and the values being the number of colors in the corresponding gradient.</dd> 
<dt>&quot;gradient( $name )&quot;</dt> 
<dd>Given the name of a gradient, returns a reference to an array of RGB triples or &quot;undef&quot; if the gradient is not found.</dd> 
<dt>&quot;register_gradient( $name, $array_ref )&quot;</dt> 
<dd>Takes the name of a (possibly new) gradient and a reference to an array of RGB triples. Stores the array as gradient for that name. If the gradient name already existed, returns a reference to the old array, &quot;undef&quot; otherwise.</dd>
</dl>
<p>An introduction, together with a large number of sample gradients can be found at Paul Bourke's webpage: http://local.wasp.uwa.edu.au/~pbourke/texture_colour/colourramp/</p> <h2>EXPORT</h2>
<p>Exports by default:</p>

<pre>  rgb2yiq(), yiq2rgb()
  rgb2cmy(), cmy2rgb()
  rgb2hls(), hls2rgb()
  rgb2hsv(), hsv2rgb()
</pre>
<p>Using the export tag &quot;:names&quot;, exports the following additional methods:</p>

<pre>  name2rgb()
  available_names()
  register_name()
  set_default_namespace()
  get_default_namespace()
</pre>
<p>Using the export tag &quot;:gradients&quot;, exports the following additional methods:</p>

<pre>  gradient()
  grad2rgb()
  available_gradients()
  register_gradient()
</pre> <h2>BUGS</h2>
<dl> 
<dt>Input parameter validation</dt> 
<dd>Most methods do <i>not</i> explicitly validate that their arguments lie in the valid range.</dd> 
<dt>Multiple namespaces</dt> 
<dd>Names containing multiple colons may not be handled correctly.</dd> 
<dt>Hue wrap-around</dt> 
<dd>While hue should be restricted to 0..360, both &quot;hsv2rgb()&quot; and &quot;hls2rgb()&quot; tolerate &quot;moderate&quot; violation of this constraint (up to +/- 359).</dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>Perl Versions</dt> 
<dd>This module has only been explicitly tested with Perl 5.8, but nothing (should) prevent it from running fine with other versions of Perl.</dd> 
<dt>Additional color space conversions</dt> 
<dd>For instance to and from XYZ, CIE, Luv; <i>if desired!</i>.</dd> 
<dt>Additional pre-defined gradients</dt> 
<dd>Suggestions welcome!</dd>
</dl> <h2>SEE ALSO</h2> <h3>Related Modules</h3>
<dl> 
<dt>Color::Rgb</dt> 
<dd>Lookup of color values for names. Similar to the &quot;names&quot; methods in this module. Requires <i>X11/rgb.txt</i>.</dd> 
<dt>Graphics::ColorNames</dt> 
<dd>Lookup of color values for names. Similar to the &quot;names&quot; methods in this module. Does <i>not</i> require <i>X11/rgb.txt</i>. Comes with several sets of predefined color names (similar to this module).</dd> 
<dt>Graphics::ColorObject</dt> 
<dd>Color space conversions, including conversions to and from XYZ and Luv. Object-oriented interface requires instantiation of a &quot;color-object&quot; for each color, which can then provide a representation of itself in all color spaces.</dd> 
<dt>Color::Scheme</dt> 
<dd>Generates pleasant color schemes (sets of colors).</dd>
</dl> <h3>Standard Color Sets</h3>
<dl> 
<dt>WWW/CSS</dt> 
<dd>The 16 (or 17, including &quot;orange&quot;) colors defined by the W3: http://www.w3.org/TR/css3-color</dd> 
<dt>SVG</dt> 
<dd>The 138 unique named colors (140 normalized unique names) defined for SVG by the W3: http://www.w3.org/TR/SVG/types.html#ColorKeywords</dd> 
<dt>X11</dt> 
<dd>The 502 unique named colors (549 normalized unique names) defined by the X11 libraries in /usr/lib/X11/rgb.txt on an X11 system</dd>
</dl> <h3>Websites</h3>
<ul> <li>Poynton's Color FAQ: http://www.poynton.com/ColorFAQ.html</li> <li>Paper on Color Conversion Algorithms: http://www.poynton.com/PDFs/coloureq.pdf</li> <li>Paul Bourke's Webpage with many relevant details: http://local.wasp.uwa.edu.au/~pbourke/texture_colour/</li>
</ul> <h3>Books</h3>
<ul> <li><b>Computer Graphics - Principles and Practice</b> by James D. Foley, Andries van Dam, Steven K. Feiner, John F. Hughes (Second Edition in C, 1990, mult. print runs) <p><i>A comprehensive reference. </i><b><i>Beware of typos in the algorithms!</i></b><i></i></p> </li> <li><b>Introduction to Computer Graphics</b> by James D. Foley, Andries van Dam, Steven K. Feiner, John F. Hughes, Richard L. Phillips (1990, mult. print runs) <p><i>A textbook based on the previous title. Possibly more accessible and</i> <i>available.</i></p> </li> <li><b>Computer Graphics - C Version</b> by Donald Hearn and M. Pauline Baker (2nd ed, 1997) <p><i>Another textbook.</i></p> </li>
</ul> <h2>AUTHOR</h2>
<p>Philipp K. Janert, &lt;janert at ieee dot org &gt;, http://www.beyondcode.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Philipp K. Janert</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.</p>
