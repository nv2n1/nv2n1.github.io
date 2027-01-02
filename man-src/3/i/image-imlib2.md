---
title: "Image::Imlib2(3)"
name: "image-imlib2"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-imlib2/"
description: "Image::Imlib2 – Interface to the Imlib2 image library"
---

<p>Image::Imlib2 – Interface to the Imlib2 image library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Image::Imlib2;
  # create a new image
  my $image = Image::Imlib2-&gt;new(200, 200);
  # or load an image
  $image = Image::Imlib2-&gt;load("foo.png");
  # Enable the alpha channel support
  $image-&gt;has_alpha(1);
  # set a colour (rgba, so this is transparent orange)
  $image-&gt;set_color(255, 127, 0, 127);
  # draw a rectangle
  $image-&gt;draw_rectangle(50, 50, 50, 50);
  # draw a filled rectangle
  $image-&gt;fill_rectangle(150, 50, 50, 50);
  # draw a line
  $image-&gt;draw_line(0, 0, 200, 50);
  # set quality before saving
  $image-&gt;set_quality(50);
  # save out
  $image-&gt;save('out.png');
  # create a polygon
  my $poly = Image::Imlib2::Polygon-&gt;new();
  # add some points
  $poly-&gt;add_point(0, 0);
  $poly-&gt;add_point(100, 0);
  $poly-&gt;add_point(100, 100);
  $poly-&gt;add_point(0, 100);
  # fill the polygon
  $poly-&gt;fill();
  # draw it closed on image
  $image-&gt;draw_polygon($poly, 1);
  # create a color range
  my $cr = Image::Imlib2::ColorRange-&gt;new();
  # add a color
  my ($distance, $red, $green, $blue, $alpha) = (15, 200, 100, 50, 20);
  $cr-&gt;add_color($distance, $red, $green, $blue, $alpha);
  # draw it
  my($x, $y, $width, $height, $angle) = (20, 30, 200, 200, 1);
  $image-&gt;fill_color_range_rectangle($cr, $x, $y,
                                     $width, $height, $angle);</code></pre><h2>DESCRIPTION</h2>
<p><b>Image::Imlib2</b> is a Perl port of Imlib2, a graphics library that does image file loading and saving as well as manipulation, arbitrary polygon support, etc. It does ALL of these operations FAST. It allows you to create colour images using a large number of graphics primitives, and output the images in a range of formats.</p>
<p>Image::Imlib2::Polygon and Image::Imlib2::ColorRange are described following Image::Imlib2 but may be referenced before their description.</p>
<p>Note that this is an early version of my attempt at a Perl interface to Imlib2. Currently, the API is just to test things out. Not everything is supported, but a great deal of functionality already exists. If you think the API can be tweaked to be a bit more intuitive, drop me a line!</p>
<p>Note that a development version of Imlib2 must be installed before installing this module.</p> <h2>Exported constants</h2> <h3>TEXT_TO_RIGHT</h3> <h3>TEXT_TO_LEFT</h3> <h3>TEXT_TO_UP</h3> <h3>TEXT_TO_DOWN</h3> <h3>TEXT_TO_ANGLE</h3>
<p>To be used as the direction parameter for text functions that accept it.</p> <h2>METHODS (Image::Imlib2)</h2> <h3>new</h3>
<p>This will create a new, blank image. If the dimensions aren't specified, it will default to 256 x 256.</p>

<pre>  my $image = Image::Imlib2-&gt;new(100, 100);
</pre>
<p>The contents of this image at creation time are undefined - they could be garbage memory. You should clear the image if necessary.</p> <h3>new_transparent</h3>
<p>This will create a new fully-transparent image. If the dimensions aren't specified, it will default to 256 x 256.</p>

<pre>  my $image = Image::Imlib2-&gt;new_transparent(100, 100);
</pre> <h3>new_using_data</h3>
<p>This will create a new image with the specified pixel data, which must be a packed string. If the dimensions are not specified, it will default to 256 x 256.</p>

<pre>  my $pixel = pack('CCCC', 255, 127, 0, 255); # ARGB
  my $image = Image::Imlib2-&gt;new_using_data(100, 100, $pixel x (100*100));
</pre> <h3>load</h3>
<p>This will load an existing graphics file and create a new image object. It reads quite a few different image formats.</p>

<pre>  my $image = Image::Imlib2-&gt;load(&quot;foo.png&quot;);
</pre> <h3>save</h3>
<p>This saves the current image out. Currently this is in PNG if the format has not been set using <b>image_set_format()</b>.</p>

<pre>  $image-&gt;save(&quot;out.png&quot;);
</pre> <h3>image_set_format (format)</h3>
<p>This will set the image format for future save operations. format is a string and may be &quot;jpeg&quot;, &quot;tiff&quot;, &quot;png&quot;, etc. The exact number of formats supported depends on how you built imlib2.</p>

<pre>  $image-&gt;image_set_format(&quot;jpeg&quot;); # Convert image to JPG
</pre> <h3>set_quality</h3>
<p>This sets the quality of the saved picture - lower the quality to get smaller filesizes.</p>

<pre>  $image-&gt;set_quality(50);
</pre> <h3>set_color (r, g, b, a) or set_colour (r, g, b, a)</h3>
<p>This sets the colour that the drawing primitives will use. You specify the red, green, blue and alpha components, which should all range from 0 to 255. The alpha component specified how transparent the colour is: 0 is fully transparent (so drawing with it will be pointless), 127 is half-transparent, and 255 is fully opaque. Many examples:</p>

<pre>  $image-&gt;set_colour(255, 255, 255, 255); # white
  $image-&gt;set_colour(  0,   0,   0, 255); # black
  $image-&gt;set_colour(127, 127, 127, 255); # 50% gray
  $image-&gt;set_colour(255,   0,   0, 255); # red
  $image-&gt;set_colour(  0, 255,   0, 255); # green
  $image-&gt;set_colour(  0,   0, 255, 255); # blue
  $image-&gt;set_colour(255, 127,   0, 127); # transparent orange
</pre>
<p>Warning: this sets a global variable for the draw color.</p> <h3>draw_point (x, y)</h3>
<p>This colours a point in the image in the currently-selected colour. Note that the coordinate system used has (0, 0) at the top left, with (50, 0) to the right of the top left, (0, 50) below the top left, and (50, 50) to the bottom right of the top left.</p>

<pre>  $image-&gt;draw_point(50, 50);
</pre> <h3>query_pixel (x, y)</h3>
<p>This returns the colour of a pixel in the image. It returns the red, green, blue and alpha components:</p>

<pre>  my($r, $g, $b, $a) = $image-&gt;query_pixel(50,50);
</pre> <h3>draw_line (x1, y1, x2, y2)</h3>
<p>This draws a line between two points in the currently-selected colour. The following draws between the (0, 0) and (100, 100) points:</p>

<pre>  $image-&gt;draw_line(0, 0, 100, 100);
</pre> <h3>draw_rectangle (x, y, w, h)</h3>
<p>This draws a the outline of a rectangle with the top left point at (x, y) and having width w and height h in the current colour.</p>

<pre>  $image-&gt;draw_rectangle(0, 0, 50, 50);
</pre> <h3>fill_rectangle (x, y, w, h)</h3>
<p>This draws a filled rectangle with the top left point at (x, y) and having width w and height h in the current colour.</p>

<pre>  $image-&gt;fill_rectangle(0, 0, 50, 50);
</pre> <h3>draw_ellipse (x, y, w, h)</h3>
<p>This draws an ellipse which has center (x, y) and horizontal amplitude of w and vertical amplitude of h in the current colour. Note that setting w and h to the same value will draw a circle.</p>

<pre>  $image-&gt;draw_ellipse(100, 100, 50, 50);
</pre> <h3>fill_ellipse (x, y, w, h)</h3>
<p>This draws a filled ellipse which has center (x, y) and horizontal amplitude of w and vertical amplitude of h in the current colour. Note that setting w and h to the same value will draw a filled circle.</p>

<pre>  $image-&gt;fill_ellipse(100, 100, 50, 50);
</pre> <h3>add_font_path (dir)</h3>
<p>This function adds the directory path to the end of the current list of directories to scan for truetype (TTF) fonts.</p>

<pre>  $image-&gt;add_font_path(&quot;./ttfonts&quot;);
</pre> <h3>load_font (font)</h3>
<p>This function will load a truetype font from the first directory in the font path that contains that font. The font name format is &quot;font_name/size&quot;. For example. If there is a font file called cinema.ttf somewhere in the font path you might use &quot;cinema/20&quot; to load a 20 pixel sized font of cinema.</p>
<p>Note that this font will be used from now on, much like set_colour does for colours.</p>

<pre>  $image-&gt;load_font(&quot;cinema/20&quot;);
</pre>
<p>Warning: this sets a global variable for the current font.</p> <h3>get_text_size (text, direction, angle)</h3>
<p>This function returns the width and height in pixels the text string would use up if drawn with the current font. direction and angle are optional and deault to TEXT_TO_RIGHT and 0, respectively.</p>

<pre>  my($w, $h) = $image-&gt;get_text_size(&quot;Imlib2 and Perl!&quot;);
  my($w1, $w2) = $image-&gt;get_text_size(&quot;Crazy text&quot;,
                                       TEXT_TO_UP, 1);
</pre> <h3>draw_text (x, y, text, direction, angle)</h3>
<p>This draws the text using the current font and colour onto the image at position (x, y). direction and angle are optional and deault to TEXT_TO_RIGHT and 0, respectively.</p>

<pre>  $image-&gt;draw_text(50, 50, &quot;Groovy, baby, yeah!&quot;);
  $image-&gt;draw_text(50, 50, &quot;Sweet, baby, yeah!&quot;,
                    TEXT_TO_UP, 1.571);
</pre> <h3>autocrop</h3>
<p>This creates a duplicate of the image which is automatically cropped to remove the background colour from the outside of the image:</p>

<pre>  my $cropped_image = $image-&gt;autocrop;
</pre> <h3>autocrop_dimensions</h3>
<p>This returns the x, y, width and height rectangle in an image which would hold the results of the autocrop method:</p>

<pre>  my($x, $y, $w, $h) = $image-&gt;autocrop_dimensions;
</pre> <h3>crop (x, y, w, h)</h3>
<p>This creates a duplicate of a x, y, width, height rectangle in the current image and returns another image.</p>

<pre>  my $cropped_image = $image-&gt;crop(0, 0, 50, 50);
</pre> <h3>blend (source_image, merge_alpha, sx, sy, sw, sh, dx, dy, dw, dh)</h3>
<p>This will blend the source rectangle x, y, width, height from the source_image onto the current image at the destination x, y location scaled to the width and height specified. If merge_alpha is set to 1 it will also modify the destination image alpha channel, otherwise the destination alpha channel is left untouched.</p>

<pre>  $image-&gt;blend($cropped_image, 0, 0, 0, 50, 50, 200, 0, 50, 50);
</pre> <h3>blur (radius)</h3>
<p>This will blur the image. A radius of 0 has no effect, 1 and above determine the blur matrix radius that determine how much to blur the image.</p>

<pre>  $image-&gt;blur(1);
</pre> <h3>sharpen (radius)</h3>
<p>This sharpens the image. The radius affects how much to sharpen by.</p>

<pre>  $image-&gt;sharpen(1);
</pre> <h3>clone ()</h3>
<p>This creates an exact duplicate of the current image.</p>

<pre>  $cloned = $image-&gt;clone;
</pre> <h3>draw_polygon (polygon, closed)</h3>
<p>This will draw polygon (of type Imlib2::Image::Polygon) on the the image. The the polygon is drawn closed is closed is 1 and open if closed is 0.</p>

<pre>  $image-&gt;draw_polygon($poly, 1);
</pre> <h3>fill_color_range_rectangle(color_range, x, y, w, h, angle);</h3>
<p>This uses the color range color_range to fille a rectangle with points x, y, x+width, y+width.</p>

<pre>  $image-&gt;fill_color_range_rectangle($cr, 10, 20, 100, 150, 0);
</pre> <h3>image_orientate (steps)</h3>
<p>This will rotate the image by steps*90 degrees, so to rotate by 90 degrees set to 1, for 180 degrees set to 2, etc.</p>

<pre>  $image-&gt;image_orientate(1);                    # Rotate by 90 degrees.
</pre> <h3>create_rotated_image(radians)</h3>
<p>Create a new image, rotated from the original by a number of radians. For example, to rotate 45 degrees:</p>

<pre>  my $rotated = $image-&gt;create_rotated_image(45 / 360 * 3.141519*2);
</pre> <h3>create_scaled_image (x, y)</h3>
<p>Create a new image, scaled from the original to the dimensions given in x and y. If x or y are 0, then retain the aspect ratio given in the other.</p>

<pre>  $image2=$image-&gt;create_scaled_image(100,100);  # Scale to 100x100 pixels
</pre> <h3>create_transparent_image (alpha)</h3>
<p>Create a new image, based upon the original but with a fixed alpha value. This will create a transparent image that you can then blend onto other images. Alpha ranges from 0 to 255:</p>

<pre>  my $new = $image-&gt;create_transparent_image(64);
</pre> <h3>create_blended_image (percent)</h3>
<p>Create a new image, which is percent% of source1 and (100-percent)% of source2. This is used for fading bedtween two images. Percent ranges from 0 to 100:</p>

<pre>  my $new = $source1-&gt;create_blended_image($source2, 50);
</pre> <h3>flip_horizontal ()</h3>
<p>This will flip/mirror the image horizontally.</p>

<pre>  $image-&gt;flip_horizontal();
</pre> <h3>flip_vertical ()</h3>
<p>This will flip/mirror the image vertically.</p>

<pre>  $image-&gt;flip_vertical();
</pre> <h3>flip_diagonal ()</h3>
<p>This will flip/mirror the current image diagonally (good for quick and dirty 90 degree rotations if used before to after a horizontal or vertical flip).</p>

<pre>  $image-&gt;flip_diagonal();
</pre> <h3>has_alpha (BOOLEAN)</h3>
<p>Queries and/or sets the alpha support flag for the image. Note that alpha is on by default when you create an image:</p>

<pre>   if ($image-&gt;has_alpha) {
      # do something requiring alpha support
   }
   # Enable the alpha channel
   $image-&gt;has_alpha(1);
</pre> <h3>set_cache_size (INT)</h3>
<p>By default, Imlib2 will not cache any images loaded from disk.</p>
<p>If you set a cache size then Imlib2 will cache all loaded images (up to this size) and will use this cache to avoid loading images from disk.</p>
<p>Sets the size of the image cache. Reducing this value will cause the cache to be emptied. You can turn off caching all together by setting this to zero.</p>
<p>Even without a cache, as long as you have a reference to an image in memory that image will be returned immediately without checking the disk.</p>

<pre>  Image::Imlib2-&gt;set_cache_size(1024 * 1024);
  my $image = Image::Imlib2-&gt;load(&quot;foo.jpg&quot;); # image loaded from disk
  ... later, somewhere else, after $image has gone away ...
  my $image = Image::Imlib2-&gt;load(&quot;foo.jpg&quot;); # same image, even if changed on disk
  ... later, somewhere else, after $image has gone away ...
  Image::Imlib2-&gt;set_cache_size(0);
  my $image  = Image::Imlib2-&gt;load(&quot;foo.jpg&quot;); # image loaded from disk  
  my $image2 = Image::Imlib2-&gt;load(&quot;foo.jpg&quot;); # same image as before, not reloaded
</pre> <h3>get_cache_size ()</h3>
<p>Returns the maximum size of the Image cache.</p> <h3>set_changes_on_disk ()</h3>
<p>Called on an Image::Imlib2 instance that you have loaded from disk, this method tells imlib that it should take extra care when caching the image for this filename. Next time the load method is called for this image's file name Imlib will check the modification time for the file on disk compared to the cached version and take appropriate action.</p>

<pre>  my $image = Image::Imlib2-&gt;load(&quot;foo.jpg&quot;);
  $image-&gt;set_changes_on_disk();
  ...later...
  # reloads image from disk if mod time has changed (otherwise use cached)
  my $image = Image::Imlib2-&gt;load(&quot;foo.jpg&quot;);
</pre>
<p>Calling this method on a loaded image tells Imlib2 to look at the disk and compare mtimes with it's loaded copy - by default, this is not the case, so even if a file changes on disk, it won't be re-loaded.</p> <h3>will_blend (BOOL)</h3>
<p>Changes the setting for whether drawing blends with existing pixels in the image or overwrites those pixels. Defaults to true. Returns the new value. If no argument is passed, just returns the current value.</p>
<p>Warning: this sets a global variable for blending.</p> <h3>find_colour</h3>
<p>This returns the x and y coordinates for the first pixel of the current colour it finds in the image. It returns undef if it doesn't find the colour:</p>

<pre>  # find a red pixel
  $i-&gt;set_colour(255, 0, 0, 255);
  my($rx, $ry) = $i-&gt;find_red;
</pre> <h3>fill</h3>
<p>This flood fills the image, starting at the x and y coordinates and filling every pixel under it with the current colour:</p>

<pre>  $i-&gt;fill($x, $y);
</pre> <h2>METHODS (Image::Imlib2::Polygon)</h2> <h3>new</h3>
<p>This will create a new polygon for use with Image::Imlib2::draw_polygon.</p>

<pre>  my $poly = Image::Imlib2::Polygon-&gt;new();
</pre> <h3>add_point (x, y)</h3>
<p>Adds a point to the polygonal construct.</p>

<pre>  $poly-&gt;add_point(10,10);
</pre> <h3>fill</h3>
<p>Fills polygon in the current context.</p>

<pre>  $poly-&gt;fill();
</pre> <h2>METHODS (Image::Imlib2::ColorRange)</h2> <h3>new</h3>
<p>Creates a new color range.</p>

<pre>  my $cr = Image::Imlib2::ColorRange-&gt;new();
</pre> <h3>add_color (distance, red, green, blue, alpha)</h3>
<p>Similar to set_colour, but adds the color to the color range at the specified distance.</p>

<pre>  $cr-&gt;add_color(10, 255, 127, 0, 66);
</pre>
<p>Warning: this sets a global variable for the draw color.</p> <h3>width</h3>
<p>Returns the current width of the image.</p>

<pre>  my $width = $image-&gt;width;
</pre> <h3>height</h3>
<p>Returns the current height of the image.</p>

<pre>  my $height = $image-&gt;height;
</pre> <h2>DEPRECATED METHOS</h2> <h3>get_width</h3>
<p>Returns the current width of the image. Use <b>width()</b> instead.</p>

<pre>  my $width = $image-&gt;get_width;
</pre> <h3>get_height</h3>
<p>Returns the current height of the image. Use <b>height()</b> instead.</p>

<pre>  my $height = $image-&gt;get_height;
</pre> <h2>AUTHOR</h2>
<p>Leon Brocard, acme@astray.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-9 Leon Brocard. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
