---
title: "Color::Calc(3)"
name: "color-calc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color-calc/"
description: "Color::Calc – Simple calculations with RGB colors."
---

<p>Color::Calc – Simple calculations with RGB colors.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Color::Calc ();
  my $background = 'green';
  print 'background: ',Color::Calc::color_html($background),";\n";
  print 'border-top: solid 1px ',Color::Calc::light_html($background),";\n";
  print 'border-bottom: solid 1px ',Color::Calc::dark_html($background),";\n";
  print 'color: ',Color::Calc::contrast_bw_html($background),";\n";</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Color::Calc&quot; module implements simple calculations with RGB colors. This can be used to create a full color scheme from a few colors.</p> <h3>USAGE</h3>
<p><i>Constructors</i></p>
<dl> 
<dt>Color::Calc-&gt;new( ... )</dt> 
<dd>This class method creates a new &quot;Color::Calc&quot; object.  <pre>  use Color::Calc();
  my $cc = new Color::Calc( 'ColorScheme' =&gt; 'X', OutputFormat =&gt; 'HTML' );
  print $cc-&gt;invert( 'white' );
    </pre> <p>It accepts the following parameters:</p> </dd>
</dl> <dl> 
<dt>ColorScheme</dt> 
<dd>One of the color schemes accepted by &quot;Graphics::ColorNames&quot;, which is used to interpret color names on input. Valid values include &quot;X&quot; (color names used in X-Windows) and &quot;HTML&quot; (color names defined in the HTML 4.0 specification). For a full list of possible values, please refer to the documentation of of &quot;Graphics::ColorNames&quot;. <p>Unlike &quot;Graphics::ColorNames&quot;, barewords are <i>always</i> interpreted as a module name under &quot;Graphics::ColorNames&quot;. If you really want to use a filename like &quot;foo&quot;, you have to write it as &quot;./foo&quot;.</p> <p>Default: &quot;X&quot; (Note: This is incompatible with HTML color names).</p> </dd> 
<dt>OutputFormat</dt> 
<dd>One of the output formats defined by this module. Possible values are:</dd>
</dl> <dl> 
<dt>tuple</dt> 
<dd>Returns a list of three values in the range 0..255. The first value is guaranteed to have a &quot;length&quot; that is not a multiple of three.</dd> 
<dt>hex</dt> 
<dd>Returns a hexadecimal RGB value as a scalar that contains a string in the format RRGGBB and a number representing the hexadecimal number 0xRRGGBB.</dd> 
<dt>html</dt> 
<dd>Returns a string compatible with W3C's HTML and CSS specifications, i.e. <i>#RRGGBB</i> or one of the sixteen HTML color names.</dd> 
<dt>obj</dt> 
<dd>(DEPRECATED) Returns a &quot;Color::Object&quot; reference. The module &quot;Color::Object&quot; must be installed, of course.</dd> 
<dt>object</dt> 
<dd>Returns a &quot;Graphics::ColorObject&quot; reference. The module &quot;Graphics::ColorObject&quot; must be installed, of course.</dd> 
<dt>pdf</dt> 
<dd>Returns a string compatible with &quot;PDF::API2&quot;, i.e. <i>#RRGGBB</i>.</dd> 
<dt>__MODEvar</dt> 
<dd>(DEPRECATED) Uses the value of $Color::Calc::MODE to select one of the above output formats. You should use &quot;local&quot; when setting this variable:  <pre>  local $Color::Calc::MODE = 'html';
    </pre> </dd>
</dl> <p>Default: &quot;__MODEvar&quot; (for compatibility)</p> 
<dl> 
<dt>Color::Calc-&gt;import( ... )</dt> 
<dd>This method creates a new, hidden object and binds its methods to the namespace of the calling module. <p>This method is usually not called directly but from perl's &quot;use&quot; statement:</p>  <pre>  use Color::Calc(
    'ColorScheme' =&gt; 'X',
    'OutputFormat' =&gt; 'HTML',
    'Prefix' =&gt; 'cc' );
  print cc_invert( 'white' );   # prints 'black'
    </pre> <p>On import, you can specify the following parameters:</p> </dd>
</dl> <dl> 
<dt>ColorScheme</dt> 
<dd>See above.</dd> 
<dt>OutputFormat</dt> 
<dd>See above.</dd> 
<dt>Prefix</dt> 
<dd>Adds a prefix to the front of the method names. The calculation methods are bound to the name <i>prefix</i>_<i>method_name</i> (the specified prefix, an underscore, the calculation method's name). Further, <i>prefix</i> is made an alias for <i>prefix</i>&quot;_get&quot;. <p>Default: &quot;color&quot;</p> </dd>
</dl> <p>Please note that with perl's &quot;use&quot; and &quot;import&quot; statemehts, omitting the list and specifying an empty list has different meanings:</p>

<pre>  use Color::Calc;      # import with default settings (see below)
  use Color::Calc();    # don't import anything
</pre> <p><i>Property &quot;set&quot;/&quot;get&quot; methods</i></p>
<p>These methods are inaccessible without a object reference, i.e. when the functions have been &quot;import&quot;ed.</p>
<dl> 
<dt>$cc-&gt;set_output_format( $format)</dt> 
<dd>Changes the output format for an existing &quot;Color::Calc&quot; object.</dd>
</dl>
<p><i>Calculation methods</i></p>
<p>All calculation methods <i>always</i> accept the following formats for $color or $color1/$color2:</p>
<ul> <li>An arrayref pointing to an array with three elements in the range 0..255 corresponding to the red, green, and blue component.</li> <li>A list of three values in the range 0..255 corresponding to the red, green, and blue component where the first value does not have 3 or a multiple of 3 digits (e.g. &quot;('0128',128,128)&quot;).</li> <li>A string containing a hexadecimal RGB value like &quot;#<i>RGB</i>&quot;/&quot;#<i>RRGGBB</i>&quot;/&quot;#<i>RRRGGGBBB</i>&quot;/..., or &quot;<i>RGB</i>&quot;/&quot;<i>RRGGBB</i>&quot;/&quot;<i>RRRGGGBBB</i>&quot;/...</li> <li>A color name accepted by &quot;Graphics::ColorNames&quot;. The interpretation is controlled by the &quot;ColorScheme&quot; parameter.</li> <li>A &quot;Graphics::ColorObject&quot; reference.</li>
</ul>
<p>The calculation methods can be either accessed through a &quot;Color::Calc&quot; object reference (here: $cc) or through the method names imported by &quot;import&quot; (here using the prefix color).</p>
<dl> 
<dt>$cc-&gt;get($color) / color($color)</dt> 
<dd>Returns $color as-is (but in the selected output format). This function can be used for color format conversion/normalisation.</dd> 
<dt>$cc-&gt;invert($color) / color_invert($color)</dt> 
<dd>Returns the inverse of $color.</dd> 
<dt>$cc-&gt;opposite($color) / color_opposite($color)</dt> 
<dd>Returns a color that is on the opposite side of the color wheel but roughly keeps the saturation and lightness.</dd> 
<dt>$cc-&gt;bw($color) / color_bw($color)</dt> 
 
<dt>$cc-&gt;grey($color) / color_grey($color)</dt> 
 
<dt>$cc-&gt;gray($color) / color_gray($color)</dt> 
<dd>Converts $color to greyscale.</dd> 
<dt>$cc-&gt;round($color, $value_count) / color_round($color, $value_count)</dt> 
<dd>Rounds each component to to the nearest number determined by dividing the range 0..255 into $value_count+1 portions. <p>The default for $value_count is 6, yielding 6^3 = 216 colors. Values that are one higher than divisors of 255 yield the best results (e.g. 3+1, 5+1, 7+1, 9+1, 15+1, 17+1, ...).</p> </dd> 
<dt>$cc-&gt;safe($color) / color_safe($color)</dt> 
<dd>Rounds each color component to a multiple of 0x33 (dec. 51) or to a named color defined in the HTML 4.01 specification. <p>Historically, these colors have been known as web-safe colors. They still provide a convenient color palette.</p> </dd> 
<dt>$cc-&gt;mix($color1, $color2 [, $alpha]) / color_mix($color1, $color2 [, $alpha])</dt> 
<dd>Returns a color that is the mixture of $color1 and $color2. <p>The optional $alpha parameter can be a value between 0.0 (use $color1 only) and 1.0 (use $color2 only), the default is 0.5.</p> </dd> 
<dt>$cc-&gt;light($color [, $alpha]) / color_light($color [, $alpha])</dt> 
<dd>Returns a lighter version of $color, i.e. returns &quot;mix($color,[255,255,255],$alpha)&quot;. <p>The optional $alpha parameter can be a value between 0.0 (use $color only) and 1.0 (use [255,255,255] only), the default is 0.5.</p> </dd> 
<dt>$cc-&gt;dark($color [, $alpha]) / color_dark($color [, $alpha])</dt> 
<dd>Returns a darker version of $color, i.e. returns &quot;mix($color,[0,0,0],$alpha)&quot;. <p>The optional $alpha parameter can be a value between 0.0 (use $color only) and 1.0 (use [0,0,0] only), the default is 0.5.</p> </dd> 
<dt>$cc-&gt;contrast($color [, $cut]) / color_contrast($color [, $cut])</dt> 
<dd>Returns a color that has the highest possible contrast to the input color. <p>This is done by setting the red, green, and blue values to 0 if the corresponding value in the input is above &quot;($cut * 255)&quot; and to 255 otherwise.</p> <p>The default for $cut is .5, representing a cutoff between 127 and 128.</p> </dd> 
<dt>$cc-&gt;contrast_bw($color [, $cut]) / color_contrast_bw($color [, $cut])</dt> 
<dd>Returns black or white, whichever has the higher contrast to $color. <p>This is done by returning black if the grey value of $color is above &quot;($cut * 255)&quot; and white otherwise.</p> <p>The default for $cut is .5, representing a cutoff between 127 and 128.</p> </dd> 
<dt>$cc-&gt;blend($color [, $alpha]) / color_blend($color [, $alpha])</dt> 
<dd>Returns a color that blends into the background, i.e. it returns &quot;mix($color,contrast($color),$alpha)&quot;. <p>The optional $alpha parameter can be a value between 0.0 (use $color only) and 1.0 (use &quot;contrast($color)&quot; only), the default is 0.5.</p> <p>The idea is that $color is the foreground color, so &quot;contrast($color)&quot; is similar to the background color. Mixing them returns a color somewhere between them.</p> <p>You might want to use &quot;mix($color, $background, $alpha)&quot; instead if you know the real background color.</p> </dd> 
<dt>$cc-&gt;blend_bw($color [, $alpha]) / color_blend_bw($color [, $alpha])</dt> 
<dd>Returns a mix of $color and black or white, whichever has the higher contrast to $color. <p>The optional $alpha parameter can be a value between 0.0 (use $color only) and 1.0 (use black/white only), the default is 0.5.</p> </dd>
</dl>
<p><i>Functions</i></p>
<p>The calculation methods are also available as functions. The output format is selected through the function name.</p>
<p>These functions are deprecated as they do not allow selecting the scheme of recognized color names, which defaults to Graphics::ColorNames::X (and is incompatible with HTML's color names).</p>
<p>By default, i.e. when no list is specified with &quot;use&quot; or &quot;import&quot;, all of these functions are exported.</p>
<dl> 
<dt>color, color_mix, ...</dt> 
<dd>Use $Color::Calc::MODE as the output format. This is the default.</dd> 
<dt>color_hex, color_mix_html, ...</dt> 
<dd>Use &quot;hex&quot; as the output format.</dd> 
<dt>color_html, color_mix_html, ...</dt> 
<dd>Use &quot;html&quot; as the output format. Please note that the color names recognized are still based on X's color names, which are incompatible with HTML. You can't use the output of these functions as input for other color_*_html functions. <p>See Color::Calc::WWW for an alternative that does not suffer from this problem.</p> </dd> 
<dt>color_pdf, color_mix_pdf, ...</dt> 
<dd>Use &quot;pdf&quot; as the output format.</dd> 
<dt>color_object, color_mix_object, ...</dt> 
<dd>Use &quot;object&quot; as the output format.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Graphics::ColorNames (required); Graphics::ColorObject (optional)</p> <h2>AUTHOR</h2>
<p>Claus Faerber &lt;CFAERBER@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2004-2010 Claus Faerber. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
