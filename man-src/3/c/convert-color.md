---
title: "Convert::Color(3)"
name: "convert-color"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-color/"
description: "\"Convert::Color\" – color space conversions and named lookups"
---

<p>&quot;Convert::Color&quot; – color space conversions and named lookups</p> <h2>SYNOPSIS</h2>
<pre><code>   use Convert::Color;
   my $color = Convert::Color-&gt;new( 'hsv:76,0.43,0.89' );
   my ( $red, $green, $blue ) = $color-&gt;rgb;
   # GTK uses 16-bit values
   my $gtk_col = Gtk2::Gdk::Color-&gt;new( $color-&gt;as_rgb16-&gt;rgb16 );
   # HTML uses #rrggbb in hex
   my $html = '&lt;td bgcolor="#' . $color-&gt;as_rgb8-&gt;hex . '"&gt;';</code></pre><h2>DESCRIPTION</h2>
<p>This module provides conversions between commonly used ways to express colors. It provides conversions between color spaces such as RGB and HSV, and it provides ways to look up colors by a name.</p>
<p>This class provides a base for subclasses which represent particular color values in particular spaces. The base class provides methods to represent the color in a few convenient forms, though subclasses may provide more specific details for the space in question.</p>
<p>For more detail, read the documentation on these classes; namely:</p>
<ul> <li>Convert::Color::RGB - red/green/blue as floats between 0 and 1</li> <li>Convert::Color::RGB8 - red/green/blue as 8-bit integers</li> <li>Convert::Color::RGB16 - red/green/blue as 16-bit integers</li> <li>Convert::Color::HSV - hue/saturation/value</li> <li>Convert::Color::HSL - hue/saturation/lightness</li> <li>Convert::Color::CMY - cyan/magenta/yellow</li> <li>Convert::Color::CMYK - cyan/magenta/yellow/key (blackness)</li>
</ul>
<p>The following classes are subclasses of one of the above, which provide a way to access predefined colors by names:</p>
<ul> <li>Convert::Color::VGA - named lookup for the basic VGA colors</li> <li>Convert::Color::X11 - named lookup of colors from X11's <i>rgb.txt</i></li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $color = Convert::Color-&gt;new( STRING );
</pre>
<p>Return a new value to represent the color specified by the string. This string should be prefixed by the name of the color space to which it applies. For example</p>

<pre>   rgb:RED,GREEN,BLUE
   rgb8:RRGGBB
   rgb16:RRRRGGGGBBBB
   hsv:HUE,SAT,VAL
   hsl:HUE,SAT,LUM
   cmy:CYAN,MAGENTA,YELLOW
   cmyk:CYAN,MAGENTA,YELLOW,KEY
   vga:NAME
   vga:INDEX
   x11:NAME
</pre>
<p>For more detail, see the constructor of the color space subclass in question.</p> <h2>METHODS</h2> <h3>rgb</h3>
<pre>   ( $red, $green, $blue ) = $color-&gt;rgb;
</pre>
<p>Returns the individual red, green and blue color components of the color value. For RGB values, this is done directly. For values in other spaces, this is done by first converting them to an RGB value using their to_rgb() method.</p> <h2>COLOR SPACE CONVERSIONS</h2>
<p>Cross-conversion between color spaces is provided by the convert_to() method, assisted by helper methods in the two color space classes involved.</p>
<p>When converting $color from color space SRC to color space DEST, the following operations are attemped, in this order. SRC and DEST refer to the names of the color spaces, e.g. &quot;rgb&quot;.</p>
<dl> 
<dt>1.</dt> 
<dd>If SRC and DEST are equal, return $color as it stands.</dd> 
<dt>2.</dt> 
<dd>If the SRC space's class provides a &quot;convert_to_DEST&quot; method, use it.</dd> 
<dt>3.</dt> 
<dd>If the DEST space's class provides a &quot;new_from_SRC&quot; constructor, call it and pass $color.</dd> 
<dt>4.</dt> 
<dd>If the DEST space's class provides a &quot;new_rgb&quot; constructor, convert $color to red/green/blue components then call it.</dd> 
<dt>5.</dt> 
<dd>If none of these operations worked, then throw an exception.</dd>
</dl>
<p>These functions may be called in the following ways:</p>

<pre>   $other = $color-&gt;convert_to_DEST();
   $other = Dest::Class-&gt;new_from_SRC( $color );
   $other = Dest::Class-&gt;new_rgb( $color-&gt;rgb );
</pre> <h3>convert_to</h3>
<pre>   $other = $color-&gt;convert_to( $space );
</pre>
<p>Attempt to convert the color into its representation in the given space. See above for the various ways this may be achieved.</p>
<p>If the relevant subclass has already been loaded (either explicitly, or implicitly by either the &quot;new&quot; or &quot;convert_to&quot; methods), then a specific conversion method will be installed in the class.</p>

<pre>   $other = $color-&gt;as_$space;
</pre>
<p>Methods of this form are currently &quot;AUTOLOAD&quot;ed if they do not yet exist, but this feature should not be relied upon - see below.</p> <h2>AUTOLOADED CONVERSION METHODS</h2>
<p>This class provides &quot;AUTOLOAD&quot; and &quot;can&quot; behaviour which automatically constructs conversion methods. The following method calls are identical:</p>

<pre>   $color-&gt;convert_to('rgb');
   $color-&gt;as_rgb;
</pre>
<p>The generated method will be stored in the package, so that future calls will not have the AUTOLOAD overhead.</p>
<p>This feature is deprecated and should not be relied upon, due to the delicate nature of &quot;AUTOLOAD&quot;.</p> <h2>OTHER METHODS</h2>
<p>As well as the above, it is likely the subclass will provide accessors to directly obtain the components of its representation in the specific space. For more detail, see the documentation for the specific subclass in question.</p> <h2>SUBCLASS METHODS</h2>
<p>This base class is intended to be subclassed to provide more color spaces.</p> <h3>register_color_space</h3>
<pre>   $class-&gt;register_color_space( $space );
</pre>
<p>A subclass should call this method to register itself as a named color space.</p> <h3>register_palette</h3>
<pre>   $class-&gt;register_palette( %args );
</pre>
<p>A subclass that provides a fixed set of color values should call this method, to set up automatic conversions that look for the closest match within the set. This conversion process is controlled by the %args:</p>
<dl> 
<dt>enumerate =&gt; STRING or CODE</dt> 
<dd>A method name or anonymous CODE reference which will be used to generate the list of color values.</dd> 
<dt>enumerate_once =&gt; STRING or CODE</dt> 
<dd>As per &quot;enumerate&quot;, but will be called only once and the results cached.</dd>
</dl>
<p>This method creates a new class method on the calling package, called &quot;closest_to&quot;.</p> <h3>closest_to</h3>
<pre>   $color = $pkg-&gt;closest_to( $orig, $space );
</pre>
<p>Returns the color in the space closest to the given value. The distance is measured in the named space; defaulting to &quot;rgb&quot; if this is not provided.</p>
<p>In the case of a tie, where two or more colors have the same distance from the target, the first one will be chosen.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
