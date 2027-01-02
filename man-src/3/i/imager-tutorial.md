---
title: "Imager::Tutorial(3)"
name: "imager-tutorial"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-tutorial/"
description: "Imager::Tutorial – an introduction to Imager."
---

<p>Imager::Tutorial – an introduction to Imager.</p> <h2>DESCRIPTION</h2> <h3>Before you start</h3>
<p>If you have the necessary knowledge, install the image format libraries you want Imager image file support for, and Imager itself, otherwise arrange to have it done.</p>
<p>You will also want some sort of image viewer tool, whether an image editor like Photoshop or the GIMP, or a web browser.</p> <h3>Hello Boxes! - A Simple Start</h3>
<p>As with any perl program it's useful to start with a #! line, and to enable strict mode:</p>

<pre>  #!/usr/bin/perl -w
  # you might to 'use warnings;' instead of the -w above
  use strict;
</pre>
<p>These lines will be omitted in further examples.</p>
<p>As with any module, you need to load it:</p>

<pre>  use Imager;
</pre>
<p>Now create a image to draw on:</p>

<pre>  my $image = Imager-&gt;new(xsize =&gt; 100, ysize =&gt; 100);
</pre>
<p>and draw a couple of filled rectangles on it:</p>

<pre>  $image-&gt;box(xmin =&gt; 0, ymin =&gt; 0, xmax =&gt; 99, ymax =&gt; 99,
              filled =&gt; 1, color =&gt; 'blue');
  $image-&gt;box(xmin =&gt; 20, ymin =&gt; 20, xmax =&gt; 79, ymax =&gt; 79,
              filled =&gt; 1, color =&gt; 'green');
</pre>
<p>Since the first box fills the whole image, it can be simplified to:</p>

<pre>  $image-&gt;box(filled =&gt; 1, color =&gt; 'blue');
</pre>
<p>and save it to a file:</p>

<pre>  $image-&gt;write(file=&gt;'tutorial1.ppm')
      or die 'Cannot save tutorial1.ppm: ', $image-&gt;errstr;
</pre>
<p>So our completed program is:</p>

<pre>  use Imager;
  
  my $image = Imager-&gt;new(xsize =&gt; 100, ysize =&gt; 100);
  
  $image-&gt;box(filled =&gt; 1, color =&gt; 'blue');
  $image-&gt;box(xmin =&gt; 20, ymin =&gt; 20, xmax =&gt; 79, ymax =&gt; 79,
              filled =&gt; 1, color =&gt; 'green');
  
  $image-&gt;write(file=&gt;'tutorial1.ppm')
      or die 'Cannot save tutorial1.ppm: ', $image-&gt;errstr;
</pre> <h3>Adding some text</h3>
<p>The first thing you need to draw text is a font object:</p>

<pre>  # use a different file, depending on the font support you have in
  # your installed Imager.
  my $font_filename = 'fontfiles/ImUgly.ttf';
  my $font = Imager::Font-&gt;new(file=&gt;$font_filename)
    or die &quot;Cannot load $font_filename: &quot;, Imager-&gt;errstr;
</pre>
<p>If you're on Windows, you can supply a face name instead:</p>

<pre>  my $font = Imager::Font-&gt;new(face=&gt;'Arial Bold')
    or die &quot;Cannot load 'Arial Bold: &quot;, Imager-&gt;errstr;
</pre>
<p>and draw the text:</p>

<pre>  my $text = &quot;Hello Boxes!&quot;;
  my $text_size = 12;
  
  $font-&gt;align(string =&gt; $text,
               size =&gt; $text_size,
               color =&gt; 'red',
               x =&gt; $image-&gt;getwidth/2,
               y =&gt; $image-&gt;getheight/2,
               halign =&gt; 'center',
               valign =&gt; 'center',
               image =&gt; $image);
</pre>
<p>So inserting this into our existing code we have:</p>

<pre>  use Imager;
  
  my $image = Imager-&gt;new(xsize =&gt; 100, ysize =&gt; 100);
  
  $image-&gt;box(xmin =&gt; 0, ymin =&gt; 0, xmax =&gt; 99, ymax =&gt; 99,
              filled =&gt; 1, color =&gt; 'blue');
  $image-&gt;box(xmin =&gt; 20, ymin =&gt; 20, xmax =&gt; 79, ymax =&gt; 79,
              filled =&gt; 1, color =&gt; 'green');
  
  # use a different file, depending on the font support you have in
  # your installed Imager.
  my $font_filename = 'fontfiles/ImUgly.ttf';
  my $font = Imager::Font-&gt;new(file=&gt;$font_filename)
    or die &quot;Cannot load $font_filename: &quot;, Imager-&gt;errstr;
  
  my $text = &quot;Hello Boxes!&quot;;
  my $text_size = 12;
  
  $font-&gt;align(string =&gt; $text,
               size =&gt; $text_size,
               color =&gt; 'red',
               x =&gt; $image-&gt;getwidth/2,
               y =&gt; $image-&gt;getheight/2,
               halign =&gt; 'center',
               valign =&gt; 'center',
               image =&gt; $image);
  
  $image-&gt;write(file=&gt;'tutorial2.ppm')
      or die 'Cannot save tutorial2.ppm: ', $image-&gt;errstr;
</pre> <h3>Using an existing image as a base</h3>
<p>To load an image from a file, first create an empty image object:</p>

<pre>  my $read_image = Imager-&gt;new;
</pre>
<p>then call the read method:</p>

<pre>  my $image_source = shift; # from the command-line
  $read_image-&gt;read(file=&gt;$image_source)
    or die &quot;Cannot load $image_source: &quot;, $image-&gt;errstr;
</pre>
<p>To keep to our working size, we'll scale the image:</p>

<pre>  # the scale() method always does a proportional scale, we don't want
  # that here
  my $scaled_image = $read_image-&gt;scaleX(pixels=&gt;100)-&gt;scaleY(pixels=&gt;100);
</pre>
<p>draw our inner box on that, and save the result:</p>

<pre>  $scaled_image-&gt;box(xmin =&gt; 20, ymin =&gt; 20, xmax =&gt; 79, ymax =&gt; 79,
              filled =&gt; 1, color =&gt; 'green');
  $scaled_image-&gt;write(file=&gt;'tutorial3.ppm')
      or die 'Cannot save tutorial3.ppm: ', $image-&gt;errstr;
</pre>
<p>so the complete program is:</p>

<pre>  use Imager;
  my $read_image = Imager-&gt;new;
  my $image_source = shift; # from the command-line
  $read_image-&gt;read(file=&gt;$image_source)
    or die &quot;Cannot load $image_source: &quot;, $image-&gt;errstr;
  # the scale() method always does a proportional scale, we don't want
  # that here
  my $scaled_image = $read_image-&gt;scaleX(pixels=&gt;100)-&gt;scaleY(pixels=&gt;100);
  $scaled_image-&gt;box(xmin =&gt; 20, ymin =&gt; 20, xmax =&gt; 79, ymax =&gt; 79,
              filled =&gt; 1, color =&gt; 'green');
  $scaled_image-&gt;write(file=&gt;'tutorial3.ppm')
      or die 'Cannot save tutorial3.ppm: ', $image-&gt;errstr;
</pre> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>REVISION</h2>
<p>$Revision$</p>
