---
title: "GD::Simple(3)"
name: "gd-simple"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-simple/"
description: "GD::Simple – Simplified interface to GD library"
---

<p>GD::Simple – Simplified interface to GD library</p> <h2>SYNOPSIS</h2>
<p>For a nice tutorial on using this module, see Gabor Szabo's article at http://perlmaven.com/drawing-images-using-gd-simple.</p><pre><code>    use GD::Simple;
    # create a new image
    $img = GD::Simple-&gt;new(400,250);
    # draw a red rectangle with blue borders
    $img-&gt;bgcolor('red');
    $img-&gt;fgcolor('blue');
    $img-&gt;rectangle(10,10,50,50);
    # draw an empty rectangle with green borders
    $img-&gt;bgcolor(undef);
    $img-&gt;fgcolor('green');
    $img-&gt;rectangle(30,30,100,100);
    # move to (80,80) and draw a green line to (100,190)
    $img-&gt;moveTo(80,80);
    $img-&gt;lineTo(100,190);
    # draw a solid orange ellipse
    $img-&gt;moveTo(110,100);
    $img-&gt;bgcolor('orange');
    $img-&gt;fgcolor('orange');
    $img-&gt;ellipse(40,40);
    # draw a black filled arc
    $img-&gt;moveTo(150,150);
    $img-&gt;fgcolor('black');
    $img-&gt;arc(50,50,0,100,gdNoFill|gdEdged);
    # draw a string at (10,180) using the default
    # built-in font
    $img-&gt;moveTo(10,180);
    $img-&gt;string('This is very simple');
    # draw a string at (280,210) using 20 point
    # times italic, angled upward 90 degrees
    $img-&gt;moveTo(280,210);
    $img-&gt;font('Times:italic');
    $img-&gt;fontsize(20);
    $img-&gt;angle(-90);
    $img-&gt;string('This is very fancy');
    # some turtle graphics
    $img-&gt;moveTo(300,100);
    $img-&gt;penSize(3,3);
    $img-&gt;angle(0);
    $img-&gt;line(20);   # 20 pixels going to the right
    $img-&gt;turn(30);   # set turning angle to 30 degrees
    $img-&gt;line(20);   # 20 pixel line
    $img-&gt;line(20);
    $img-&gt;line(20);
    $img-&gt;turn(-90); # set turning angle to -90 degrees
    $img-&gt;line(50);  # 50 pixel line
    # draw a cyan polygon edged in blue
    my $poly = GD::Polygon-&gt;new;
    $poly-&gt;addPt(150,100);
    $poly-&gt;addPt(199,199);
    $poly-&gt;addPt(100,199);
    $img-&gt;bgcolor('cyan');
    $img-&gt;fgcolor('blue');
    $img-&gt;penSize(1,1);
    $img-&gt;polygon($poly);
   # convert into png data
   print $img-&gt;png;</code></pre><h2>DESCRIPTION</h2>
<p>GD::Simple is a subclass of the GD library that shortens many of the long GD method calls by storing information about the pen color, size and position in the GD object itself. It also adds a small number of &quot;turtle graphics&quot; style calls for those who prefer to work in polar coordinates. In addition, the library allows you to use symbolic names for colors, such as &quot;chartreuse&quot;, and will manage the colors for you.</p> <h3>The Pen</h3>
<p>GD::Simple maintains a &quot;pen&quot; whose settings are used for line- and shape-drawing operations. The pen has the following properties:</p>
<dl> 
<dt>fgcolor</dt> 
<dd>The pen foreground color is the color of lines and the borders of filled and unfilled shapes.</dd> 
<dt>bgcolor</dt> 
<dd>The pen background color is the color of the contents of filled shapes.</dd> 
<dt>pensize</dt> 
<dd>The pen size is the width of the pen. Larger sizes draw thicker lines.</dd> 
<dt>position</dt> 
<dd>The pen position is its current position on the canvas in (X,Y) coordinates.</dd> 
<dt>angle</dt> 
<dd>When drawing in turtle mode, the pen angle determines the current direction of lines of relative length.</dd> 
<dt>turn</dt> 
<dd>When drawing in turtle mode, the turn determines the clockwise or counterclockwise angle that the pen will turn before drawing the next line.</dd> 
<dt>font</dt> 
<dd>The font to use when drawing text. Both built-in bitmapped fonts and TrueType fonts are supported.</dd> 
<dt>fontsize</dt> 
<dd>The size of the font to use when drawing with TrueType fonts.</dd>
</dl>
<p>One sets the position and properties of the pen and then draws. As the drawing progresses, the position of the pen is updated.</p> <h3>Methods</h3>
<p>GD::Simple introduces a number of new methods, a few of which have the same name as GD::Image methods, and hence change their behavior. In addition to these new methods, GD::Simple objects support all of the GD::Image methods. If you make a method call that isn't directly supported by GD::Simple, it refers the request to the underlying GD::Image object. Hence one can load a JPEG image into GD::Simple and declare it to be TrueColor by using this call, which is effectively inherited from GD::Image:</p>

<pre>  my $img = GD::Simple-&gt;newFromJpeg('./myimage.jpg',1);
</pre>
<p>The rest of this section describes GD::Simple-specific methods.</p>
<dl> 
<dt>$img = GD::Simple-&gt;new($x,$y [,$truecolor])</dt> 
 
<dt>$img = GD::Simple-&gt;new($gd)</dt> 
<dd>Create a new GD::Simple object. There are two forms of <b>new()</b>. In the first form, pass the width and height of the desired canvas, and optionally a boolean flag to request a truecolor image. In the second form, pass a previously-created GD::Image object.</dd> 
<dt>GD::Simple-&gt;class('GD');</dt> 
 
<dt>GD::Simple-&gt;class('GD::SVG');</dt> 
<dd>Select whether <b>new()</b> should use GD or GD::SVG internally. Call GD::Simple-&gt;class('GD::SVG') before calling <b>new()</b> if you wish to generate SVG images. <p>If future GD subclasses are created, this method will subport them.</p> </dd> 
<dt>$img-&gt;moveTo($x,$y)</dt> 
<dd>This call changes the position of the pen without drawing. It moves the pen to position ($x,$y) on the drawing canvas.</dd> 
<dt>$img-&gt;move($dx,$dy)</dt> 
 
<dt>$img-&gt;move($dr)</dt> 
<dd>This call changes the position of the pen without drawing. When called with two arguments it moves the pen $dx pixels to the right and $dy pixels downward. When called with one argument it moves the pen $dr pixels along the vector described by the current pen angle.</dd> 
<dt>$img-&gt;lineTo($x,$y)</dt> 
<dd>The <b>lineTo()</b> call simultaneously draws and moves the pen. It draws a line from the current pen position to the position defined by ($x,$y) using the current pen size and color. After drawing, the position of the pen is updated to the new position.</dd> 
<dt>$img-&gt;line($x1,$y1,$x2,$y2 [,$color])</dt> 
 
<dt>$img-&gt;line($dx,$dy)</dt> 
 
<dt>$img-&gt;line($dr)</dt> 
<dd>The <b>line()</b> call simultaneously draws and moves the pen. When called with two arguments it draws a line from the current position of the pen to the position $dx pixels to the right and $dy pixels down. When called with one argument, it draws a line $dr pixels long along the angle defined by the current pen angle. <p>When called with four or five arguments, <b>line()</b> behaves like GD::Image-&gt;<b>line()</b>.</p> </dd> 
<dt>$img-&gt;clear</dt> 
<dd>This method clears the canvas by painting over it with the current background color.</dd> 
<dt>$img-&gt;rectangle($x1,$y1,$x2,$y2)</dt> 
<dd>This method draws the rectangle defined by corners ($x1,$y1), ($x2,$y2). The rectangle's edges are drawn in the foreground color and its contents are filled with the background color. To draw a solid rectangle set bgcolor equal to fgcolor. To draw an unfilled rectangle (transparent inside), set bgcolor to undef.</dd> 
<dt>$img-&gt;ellipse($width,$height)</dt> 
<dd>This method draws the ellipse centered at the current location with width $width and height $height. The ellipse's border is drawn in the foreground color and its contents are filled with the background color. To draw a solid ellipse set bgcolor equal to fgcolor. To draw an unfilled ellipse (transparent inside), set bgcolor to undef.</dd> 
<dt>$img-&gt;arc([$cx,$cy,] $width,$height,$start,$end [,$style])</dt> 
<dd>This method draws filled and unfilled arcs, at the current position, with the current fore- and background colors. See GD for a description of the arguments. To draw a solid arc (such as a pie wedge) set bgcolor equal to fgcolor. To draw an unfilled arc, set bgcolor to undef.</dd> 
<dt>$img-&gt;polygon($poly)</dt> 
<dd>This method draws filled and unfilled polygon using the current settings of fgcolor for the polygon border and bgcolor for the polygon fill color. See GD for a description of creating polygons. To draw a solid polygon set bgcolor equal to fgcolor. To draw an unfilled polygon, set bgcolor to undef.</dd> 
<dt>$img-&gt;polyline($poly)</dt> 
<dd>This method draws polygons without closing the first and last vertices (similar to GD::Image-&gt;<b>unclosedPolygon()</b>). It uses the fgcolor to draw the line.</dd> 
<dt>$img-&gt;string($string)</dt> 
<dd>This method draws the indicated string starting at the current position of the pen. The pen is moved to the end of the drawn string. Depending on the font selected with the <b>font()</b> method, this will use either a bitmapped GD font or a TrueType font. The angle of the pen will be consulted when drawing the text. For TrueType fonts, any angle is accepted. For GD bitmapped fonts, the angle can be either 0 (draw horizontal) or -90 (draw upwards). <p>For consistency between the TrueType and GD font behavior, the string is always drawn so that the current position of the pen corresponds to the bottom left of the first character of the text. This is different from the GD behavior, in which the first character of bitmapped fonts hangs down from the pen point.</p> <p>This method returns a polygon indicating the bounding box of the rendered text. If an error occurred (such as invalid font specification) it returns undef and an error message in $@.</p> </dd> 
<dt>$metrics = $img-&gt;fontMetrics</dt> 
 
<dt>($metrics,$width,$height) = GD::Simple-&gt;fontMetrics($font,$fontsize,$string)</dt> 
<dd>This method returns information about the current font, most commonly a TrueType font. It can be invoked as an instance method (on a previously-created GD::Simple object) or as a class method (on the 'GD::Simple' class). <p>When called as an instance method, <b>fontMetrics()</b> takes no arguments and returns a single hash reference containing the metrics that describe the currently selected font and size. The hash reference contains the following information:</p>  <pre>  xheight      the base height of the font from the bottom to the top of
               a lowercase 'm'
  ascent       the length of the upper stem of the lowercase 'd'
  descent      the length of the lower step of the lowercase 'j'
  lineheight   the distance from the bottom of the 'j' to the top of
               the 'd'
  leading      the distance between two adjacent lines
    </pre> <p>This description and code was changed with 2.75.</p> </dd> 
<dt>($delta_x,$delta_y)= $img-&gt;stringBounds($string)</dt> 
<dd>This method indicates the X and Y offsets (which may be negative) that will occur when the given string is drawn using the current font, fontsize and angle. When the string is drawn horizontally, it gives the width and height of the string's bounding box.</dd> 
<dt>$delta_x = $img-&gt;stringWidth($string)</dt> 
<dd>This method indicates the width of the string given the current font, fontsize and angle. It is the same as ($img-&gt;stringBounds($string))[0]</dd> 
<dt>($x,$y) = $img-&gt;curPos</dt> 
<dd>Return the current position of the pen. Set the current position using <b>moveTo()</b>.</dd> 
<dt>$font = $img-&gt;font([$newfont] [,$newsize])</dt> 
<dd>Get or set the current font. Fonts can be GD::Font objects, TrueType font file paths, or fontconfig font patterns like &quot;Times:italic&quot; (see fontconfig). The latter feature requires that you have the fontconfig library installed and are using libgd version 2.0.33 or higher. <p>As a shortcut, you may pass two arguments to set the font and the fontsize simultaneously. The fontsize is only valid when drawing with TrueType fonts.</p> </dd> 
<dt>$size = $img-&gt;fontsize([$newfontsize])</dt> 
<dd>Get or set the current font size. This is only valid for TrueType fonts.</dd> 
<dt>$size = $img-&gt;penSize([$newpensize])</dt> 
<dd>Get or set the current pen width for use during line drawing operations.</dd> 
<dt>$angle = $img-&gt;angle([$newangle])</dt> 
<dd>Set the current angle for use when calling <b>line()</b> or <b>move()</b> with a single argument. <p>Here is an example of using <b>turn()</b> and <b>angle()</b> together to draw an octagon. The first line drawn is the downward-slanting top right edge. The last line drawn is the horizontal top of the octagon.</p>  <pre>  $img-&gt;moveTo(200,50);
  $img-&gt;angle(0);
  $img-&gt;turn(360/8);
  for (1..8) { $img-&gt;line(50) }
    </pre> </dd> 
<dt>$angle = $img-&gt;turn([$newangle])</dt> 
<dd>Get or set the current angle to turn prior to drawing lines. This value is only used when calling <b>line()</b> or <b>move()</b> with a single argument. The turning angle will be applied to each call to <b>line()</b> or <b>move()</b> just before the actual drawing occurs. <p>Angles are in degrees. Positive values turn the angle clockwise.</p> </dd> 
<dt>$color = $img-&gt;fgcolor([$newcolor])</dt> 
<dd>Get or set the pen's foreground color. The current pen color can be set by (1) using an (r,g,b) triple; (2) using a previously-allocated color from the GD palette; or (3) by using a symbolic color name such as &quot;chartreuse.&quot; The list of color names can be obtained using <b>color_names()</b>. The special color name 'transparent' will create a completely transparent color.</dd> 
<dt>$color = $img-&gt;bgcolor([$newcolor])</dt> 
<dd>Get or set the pen's background color. The current pen color can be set by (1) using an (r,g,b) triple; (2) using a previously-allocated color from the GD palette; or (3) by using a symbolic color name such as &quot;chartreuse.&quot; The list of color names can be obtained using <b>color_names()</b>. The special color name 'transparent' will create a completely transparent color.</dd> 
<dt>$index = $img-&gt;translate_color(@args)</dt> 
<dd>Translates a color into a GD palette or TrueColor index. You may pass either an (r,g,b) triple or a symbolic color name. If you pass a previously-allocated index, the method will return it unchanged.</dd> 
<dt>$index = $img-&gt;alphaColor(@args,$alpha)</dt> 
<dd>Creates an alpha color. You may pass either an (r,g,b) triple or a symbolic color name, followed by an integer indicating its opacity. The opacity value ranges from 0 (fully opaque) to 127 (fully transparent).</dd> 
<dt>@names = GD::Simple-&gt;color_names</dt> 
 
<dt>$translate_table = GD::Simple-&gt;color_names</dt> 
<dd>Called in a list context, <b>color_names()</b> returns the list of symbolic color names recognized by this module. Called in a scalar context, the method returns a hash reference in which the keys are the color names and the values are array references containing [r,g,b] triples.</dd> 
<dt>$gd = $img-&gt;gd</dt> 
<dd>Return the internal GD::Image object. Usually you will not need to call this since all GD methods are automatically referred to this object.</dd> 
<dt>($red,$green,$blue) = GD::Simple-&gt;HSVtoRGB($hue,$saturation,$value)</dt> 
<dd>Convert a Hue/Saturation/Value (HSV) color into an RGB triple. The hue, saturation and value are integers from 0 to 255.</dd> 
<dt>($hue,$saturation,$value) = GD::Simple-&gt;RGBtoHSV($red,$green,$blue)</dt> 
<dd>Convert a Red/Green/Blue (RGB) value into a Hue/Saturation/Value (HSV) triple. The hue, saturation and value are integers from 0 to 255.</dd>
</dl> <h2>COLORS</h2>
<p>This script will create an image showing all the symbolic colors.</p>

<pre> #!/usr/bin/perl
 use strict;
 use GD::Simple;
 my @color_names = GD::Simple-&gt;color_names;
 my $cols = int(sqrt(@color_names));
 my $rows = int(@color_names/$cols)+1;
 my $cell_width    = 100;
 my $cell_height   = 50;
 my $legend_height = 16;
 my $width       = $cols * $cell_width;
 my $height      = $rows * $cell_height;
 my $img = GD::Simple-&gt;new($width,$height);
 $img-&gt;font(gdSmallFont);
 for (my $c=0; $c&lt;$cols; $c++) {
   for (my $r=0; $r&lt;$rows; $r++) {
     my $color = $color_names[$c*$rows + $r] or next;
     my @topleft  = ($c*$cell_width,$r*$cell_height);
     my @botright = ($topleft[0]+$cell_width,$topleft[1]+$cell_height-$legend_height);
     $img-&gt;bgcolor($color);
     $img-&gt;fgcolor($color);
     $img-&gt;rectangle(@topleft,@botright);
     $img-&gt;moveTo($topleft[0]+2,$botright[1]+$legend_height-2);
     $img-&gt;fgcolor('black');
     $img-&gt;string($color);
   }
 }
 print $img-&gt;png;
</pre> <h2>AUTHOR</h2>
<p>The GD::Simple module is copyright 2004, Lincoln D. Stein. It is distributed under the same terms as Perl itself. See the &quot;Artistic License&quot; in the Perl source code distribution for licensing terms.</p>
<p>The latest versions of GD.pm are available at https://github.com/lstein/Perl-GD</p> <h2>SEE ALSO</h2>
<p>GD, GD::Polyline, GD::SVG, Image::Magick</p>
