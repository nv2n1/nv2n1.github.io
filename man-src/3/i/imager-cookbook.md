---
title: "Imager::Cookbook(3)"
name: "imager-cookbook"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-cookbook/"
description: "Imager::Cookbook – recipes working with Imager"
---

<p>Imager::Cookbook – recipes working with Imager</p> <h2>DESCRIPTION</h2>
<p>Various simple and not so simple ways to do things with Imager.</p> <h2>FILES</h2>
<p>This is described in detail in Imager::Files.</p> <h3>Reading an image from a file</h3>
<pre>  my $image = Imager-&gt;new;
  $image-&gt;read(file=&gt;$filename) or die $image-&gt;errstr;
</pre>
<p>Or:</p>

<pre>  my $image = Imager-&gt;new(file =&gt; $filename)
    or die Imager-&gt;errstr;
</pre>
<p>See Imager::Files.</p> <h3>Writing an image to a file</h3>
<pre>  $image-&gt;write(file=&gt;$filename) or die $image-&gt;errstr;
</pre> <h3>Write an animated GIF</h3>
<pre>  # build an array of images to use in the gif
  my  @images;
  # synthesize the images or read them from files, it doesn't matter
  ...
  # write the gif
  Imager-&gt;write_multi({ file=&gt;$filename, type=&gt;'gif' }, @images)
    or die Imager-&gt;errstr;
</pre>
<p>See &quot;Writing an animated GIF&quot; in Imager::Files for a more detailed example.</p> <h3>Reading multiple images from one file</h3>
<p>Some formats, like GIF and TIFF support multiple images per file. Use the <b>read_multi()</b> method to read them:</p>

<pre>  my @images = Imager-&gt;read_multi(file=&gt;$filename)
    or die Imager-&gt;errstr;
</pre> <h3>Converting from one file format to another</h3>
<p>This is as simple as reading the original file and writing the new file, for single images:</p>

<pre>  my $image = Imager-&gt;new;
  # Imager auto-detects the input file type
  $image-&gt;read(file =&gt; $input_filename)
    or die $image-&gt;errstr;
  # Imager derives the output file format from the filename
  $image-&gt;write(file =&gt; $output_filename)
    or die $image-&gt;errstr;
  # or you can supply a type parameter:
  $image-&gt;write(file =&gt; $output_filename, type =&gt; 'gif')
    or die $image-&gt;errstr;
</pre>
<p>The main issue that can occur with this is if the input file has transparency and the output file format doesn't support that. This can be a problem when converting from GIF files to JPEG files for example.</p>
<p>By default, if the output format doesn't support transparency, Imager will compose the image onto a black background. You can override that by supplying an &quot;i_background&quot; option to write() or write_multi():</p>

<pre>  $image-&gt;write(file =&gt; &quot;foo.jpg&quot;, i_background =&gt; &quot;#808080&quot;)
    or die $image-&gt;errstr;
</pre>
<p>Some formats support multiple files, so if you want to convert from say TIFF to JPEG, you'll need multiple output files:</p>

<pre>  my @images = Imager-&gt;read_multi(file =&gt; 'input.tif')
    or die Imager-&gt;errstr;
  my $index = 1;
  for my $image (@images) {
    $image-&gt;write(file =&gt; sprintf('output%02d.jpg', $index++))
      or die $image-&gt;errstr;
  }
</pre> <h3>Transparent PNG</h3>
<p>To save to a transparent PNG (or GIF or TIFF) you need to start with an image with transparency.</p>
<p>To make a transparent image, create an image object with 2 or 4 channels:</p>

<pre>  # RGB with alpha channel
  my $rgba = Imager-&gt;new(xsize =&gt; $width, ysize =&gt; $height, channels =&gt; 4);
  # Gray with alpha channel
  my $graya = Imager-&gt;new(xsize =&gt; $width, ysize =&gt; $height, channels =&gt; 2);
</pre>
<p>By default, the created image will be transparent.</p>
<p>Otherwise, if you have an existing image file with transparency, simply read it, and the transparency will be preserved.</p> <h2>IMAGE SYNTHESIS</h2> <h3>Creating an image</h3>
<p>To create a simple RGB image, supply the image width and height to the <b>new()</b> method:</p>

<pre>  my $rgb = Imager-&gt;new(xsize=&gt;$width, ysize=&gt;$height);
</pre>
<p>If you also want an alpha channel:</p>

<pre>  my $rgb_alpha = Imager-&gt;new(xsize=&gt;$width, ysize=&gt;$height, channels=&gt;4);
</pre>
<p>To make a gray-scale image:</p>

<pre>  my $gray = Imager-&gt;new(xsize=&gt;$width, ysize=&gt;$height, channels=&gt;1);
</pre>
<p>and a gray-scale image with an alpha channel:</p>

<pre>  my $gray_alpha = Imager-&gt;new(xsize=&gt;$width, ysize=&gt;$height, channels=&gt;2);
</pre>
<p>When a new image is created this way all samples are set to zero - black for 1 or 3 channel images, transparent black for 2 or 4 channel images.</p>
<p>You can also create paletted images and images with more than 8-bits per channel, see Imager::ImageTypes for more details.</p> <h3>Setting the background of a new image</h3>
<p>To set the background of a new image to a solid color, use the <b>box()</b> method with no limits, and &quot;filled=&gt;1&quot;:</p>

<pre>  $image-&gt;box(filled=&gt;1, color=&gt;$color);
</pre>
<p>As always, a color can be specified as an Imager::Color object:</p>

<pre>  my $white = Imager::Color-&gt;new(255, 255, 255);
  $image-&gt;box(filled=&gt;1, color=&gt;$white);
</pre>
<p>or you supply any single scalar that Imager::Color's <b>new()</b> method accepts as a color description:</p>

<pre>  $image-&gt;box(filled=&gt;1, color=&gt;'white');
  $image-&gt;box(filled=&gt;1, color=&gt;'#FF0000');
  $image-&gt;box(filled=&gt;1, color=&gt;[ 255, 255, 255 ]);
</pre>
<p>You can also fill the image with a fill object:</p>

<pre>  use Imager::Fill;
  # create the fill object
  my $fill = Imager::Fill-&gt;new(hatch=&gt;'check1x1')
  $image-&gt;box(fill=&gt;$fill);
  # let Imager create one automatically
  $image-&gt;box(fill=&gt;{ hatch=&gt;'check1x1' });
</pre>
<p>See Imager::Fill for information on Imager's fill objects.</p> <h3>Create an image from raw RGB data</h3>
<p>If your data matches the layout supported by Imager's &quot;RAW&quot; in Imager::Files file support closely enough, you can simply read the data as if it was a raw file:</p>

<pre>  my $img = Imager-&gt;new(
    (
     filetype =&gt; &quot;raw&quot;,
     xsize =&gt; $width,
     ysize =&gt; $height,
     # stored as RGBXRGBX where X is dropped
     raw_interleave =&gt; 0,
     raw_datachannels =&gt; 4,
     raw_storechannels =&gt; 3,
    );
</pre>
<p>If the channel order doesn't match you can further use the &quot;<b>combine()</b>&quot; in Imager::Transformations method to extract the channels in the correct order, eg. if the source data above was in &quot;BGRX&quot; format instead of &quot;RGBX&quot;:</p>

<pre>  my $img2 = $im-&gt;combine(src      =&gt; [ $img, $img, $img ],
                          channels =&gt; [ 2,    1,    0    ]);
</pre>
<p>Adapted from perl monks &lt;https://perlmonks.org/?node_id=11139983&gt;.</p>
<p>For more control you can use the <b>setsamples()</b> method to set pixels directly to the image:</p>

<pre>  # for AGBR data in $data
  my $img = Imager-&gt;new(xsize =&gt; $width, ysize =&gt; $height, channels =&gt; 4);
  my $rowbytes = $width * 4;
  my @chans = [ 3, 1, 2, 0 ];
  for my $row (0 .. $height) {
    $img-&gt;setsamples
      (
      y =&gt; $row,
      data =&gt; $data,
      offset =&gt; $rowbytes * $row,
      channels =&gt; \@chans,
      type =&gt; '8bit',
      );
  }
</pre> <h2>WORLD WIDE WEB</h2>
<p>As with any CGI script it's up to you to validate data and set limits on any parameters supplied to Imager.</p>
<p>For example, if you allow the caller to set the size of an output image you should limit the size to prevent the client from specifying an image size that will consume all available memory.</p>
<p>This is beside any other controls you need over access to data.</p>
<p>See CGI for a module useful for processing CGI submitted data.</p> <h3>Returning an image from a CGI script</h3>
<p>This is similar to writing to a file, but you also need to supply the information needed by the web browser to identify the file format:</p>

<pre>  my $img = ....; # create the image and generate the contents
  ++$|; # make sure the content type isn't buffered
  print &quot;Content-Type: image/png\n\n&quot;;
  binmode STDOUT;
  $img-&gt;write(fd=&gt;fileno(STDOUT), type=&gt;'png')
    or die $img-&gt;errstr;
</pre>
<p>You need to set the Content-Type header depending on the file format you send to the web browser.</p>
<p>If you want to supply a content-length header, write the image to a scalar as a buffer:</p>

<pre>  my $img = ....; # create the image and generate the contents
  my $data;
  $img-&gt;write(type=&gt;'png', data=&gt;\$data)
    or die $img-&gt;errstr;
  print &quot;Content-Type: image/png\n&quot;;
  print &quot;Content-Length: &quot;,length($data),&quot;\n\n&quot;;
  binmode STDOUT;
  print $data;
</pre>
<p>See &quot;samples/samp-scale.cgi&quot; and &quot;samples/samp-image.cgi&quot; for a couple of simple examples of producing an image from CGI.</p> <h3>Inserting a CGI image in a page</h3>
<p>There's occasionally confusion on how to display an image generated by Imager in a page generated by a CGI.</p>
<p>Your web browser handles this process as two requests, one for the HTML page, and another for the image itself.</p>
<p>Each request needs to perform validation since an attacker can control the values supplied to both requests.</p>
<p>How you make the data available to the image generation code depends on your application.</p>
<p>See &quot;samples/samp-form.cgi&quot; and &quot;samples/samp-image.cgi&quot; in the Imager distribution for one approach. The POD in &quot;samp-form.cgi&quot; also discusses some of the issues involved.</p> <h3>Parsing an image posted via CGI</h3>
<p>&quot;WARNING&quot;: file format attacks have become a common attack vector, make sure you have up to date image file format libraries, otherwise trying to parse uploaded files, whether with Imager or some other tool, may result in a remote attacker being able to run their own code on your system.</p>
<p>If your HTML form uses the correct magic, it can upload files to your CGI script, in particular, you need to use &quot; method=&quot;post&quot; &quot; and &quot;enctype=&quot;multipart/form-data&quot;&quot; in the &quot;form&quot; tag, and use &quot;type=&quot;file&quot;&quot; in the &quot;input&quot;, for example:</p>

<pre>  &lt;form action=&quot;/cgi-bin/yourprogram&quot; method=&quot;post&quot; 
        enctype=&quot;multipart/form-data&quot;&gt;
    &lt;input type=&quot;file&quot; name=&quot;myimage&quot; /&gt;
    &lt;input type=&quot;submit value=&quot;Upload Image&quot; /&gt;
  &lt;/form&gt;
</pre>
<p>To process the form:</p>
<dl> 
<dt>1.</dt> 
<dd>first check that the user supplied a file</dd> 
<dt>2.</dt> 
<dd>get the file handle</dd> 
<dt>3.</dt> 
<dd>have Imager read the image</dd>
</dl>

<pre>  # returns the client's name for the file, don't open this locally
  my $cgi = CGI-&gt;new;
  # 1. check the user supplied a file
  my $filename = $cgi-&gt;param('myimage');
  if ($filename) {
    # 2. get the file handle
    my $fh = $cgi-&gt;upload('myimage');
    if ($fh) {
      binmode $fh;
      
      # 3. have Imager read the image
      my $img = Imager-&gt;new;
      if ($img-&gt;read(fh=&gt;$fh)) {
        # we can now process the image
      }
    }
    # else, you probably have an incorrect form or input tag
  }
  # else, the user didn't select a file
</pre>
<p>See &quot;samples/samp-scale.cgi&quot; and &quot;samples/samp-tags.cgi&quot; in the Imager distribution for example code.</p>
<p>You may also want to set limits on the size of the image read, using Imager's &quot;set_file_limits&quot; method, documented in &quot;<b>set_file_limits()</b>&quot; in Imager::Files. For example:</p>

<pre>  # limit to 10 million bytes of memory usage
  Imager-&gt;set_file_limits(bytes =&gt; 10_000_000);
  # limit to 1024 x 1024
  Imager-&gt;set_file_limits(width =&gt; 1024, height =&gt; 1024);
</pre> <h2>DRAWING</h2> <h3>Adding a border to an image</h3>
<p>First make a new image with space for the border:</p>

<pre>  my $border_width = ...;
  my $border_height = ...;
  my $out = Imager-&gt;new(xsize =&gt; $source-&gt;getwidth() + 2 * $border_width,
                        ysize =&gt; $source-&gt;getheight() + 2 * $border_height,
                        bits =&gt; $source-&gt;bits,
                        channels =&gt; $source-&gt;getchannels);
</pre>
<p>Then paste the source image into the new image:</p>

<pre>  $out-&gt;paste(left =&gt; $border_width,
              top =&gt; $border_height,
              img =&gt; $source);
</pre>
<p>Whether you draw the border before or after pasting the original image depends on whether you want the border to overlap the image, for example a semi-transparent border drawn after pasting the source image could overlap the edge without hiding it.</p>
<p>If you want a solid border you could just fill the image before pasting the source for simplicity:</p>

<pre>  $out-&gt;box(filled=&gt;1, color=&gt;'red');
  $out-&gt;paste(left =&gt; $border_width,
              top =&gt; $border_height,
              img =&gt; $source);
</pre> <h2>TEXT</h2> <h3>Drawing text</h3> <h3>Aligning text</h3> <h3>Measuring text</h3> <h3>Word wrapping text</h3> <h3>Shearing (slanting) or Rotating text</h3>
<p>This requires that you have Imager installed with FreeType 2.x support installed, and that the font be created using the FreeType 2.x driver, for example:</p>

<pre>  my $font = Imager::Font-&gt;new(file=&gt;$fontfile, type=&gt;'ft2');
</pre>
<p>First you need a transformation matrix, for shearing that could be:</p>

<pre>  my $angle_in_radians = ...;
  my $tan_angle = sin($angle_rads) / cos($angle_rads);
  # shear horizontally, supply this as y instead to do it vertically
  my $matrix = Imager::Matrix2d-&gt;shear(x=&gt;$tan_angle);
</pre>
<p>For rotation that would be:</p>

<pre>  my $matrix = Imager::Matrix2d-&gt;rotate(radians =&gt; $angle_in_radians);
</pre>
<p>or:</p>

<pre>  my $matrix = Imager::Matrix2d-&gt;rotate(degrees =&gt; $angle_in_degrees);
</pre>
<p>Feed that to the font object:</p>

<pre>  $font-&gt;transform(matrix =&gt; $matrix);
</pre>
<p>and draw the text as normal:</p>

<pre>  $image-&gt;string(string =&gt; $text,
                 x =&gt; $where_x,
                 y =&gt; $where_y,
                 color =&gt; $color,
                 font =&gt; $font);
</pre>
<p>See samples/slant_text.pl for a comprehensive example, including calculating the transformed bounding box to create an image to fit the transformed text into.</p> <h2>IMAGE TRANSFORMATION</h2> <h3>Shearing an image</h3> <h3>Convert to gray-scale</h3>
<p>To convert an RGB image to a gray-scale image, use the convert method:</p>

<pre>  my $grey = $image-&gt;convert(preset =&gt; 'gray');
</pre>
<p><b>convert()</b> returns a new image.</p>
<p>See: &quot;Color transformations&quot; in Imager::Transformations</p> <h2>METADATA</h2> <h3>Image format</h3>
<p>When Imager reads a file it does a magic number check to determine the file type, so &quot;foo.png&quot; could actually be a GIF image, and Imager will read it anyway.</p>
<p>You can check the actual format of the image by looking at the &quot;i_format&quot; tag.</p>

<pre>  my $format = $image-&gt;tags(name=&gt;'i_format');
</pre> <h3>Image spatial resolution</h3>
<p>Most image file formats store information about the physical size of the pixels, though in some cases that information isn't useful.</p>
<p>Imager stores this information in the tags &quot;i_xres&quot; and &quot;i_yres&quot;, and this is always stored in dots per inch.</p>
<p>Some formats, including TIFF and JPEG allow you to change the units spatial resolution information is stored in, if you set the tag that changes this the Imager will convert &quot;i_xres&quot; and &quot;i_yres&quot; to those units when it writes the file.</p>
<p>For example to set the resolution to 300 dpi:</p>

<pre>  $image-&gt;settag(name =&gt; 'i_xres', value =&gt; 300);
  $image-&gt;settag(name =&gt; 'i_yres', value =&gt; 300);
</pre>
<p>If you want the file format to store the resolution in some other unit, for example you can write a TIFF file that stores the resolution in pixels per centimeter, you would do:</p>

<pre>  # 150 pixels/cm
  $image-&gt;settag(name =&gt; 'i_xres', value =&gt; 150 * 2.54);
  $image-&gt;settag(name =&gt; 'i_yres', value =&gt; 150 * 2.54);
  $image-&gt;settag(name =&gt; 'tiff_resolutionunit', value =&gt; 3);
</pre>
<p>Keywords: DPI</p> <h2>IMAGE MANIPULATION</h2> <h3>Replacing a color with transparency</h3>
<p>To replace a color with transparency you can use the &quot;<b>difference()</b>&quot; in Imager::Filters method.</p>

<pre>  # make a work image the same size as our input
  my $work = Imager-&gt;new(xsize =&gt; $in-&gt;getwidth, ysize =&gt; $in-&gt;getheight,
                         channels =&gt; $in-&gt;getchannels);
  # and fill it with the color we want transparent
  $work-&gt;box(filled =&gt; 1, color =&gt; $color);
  # get an image with that color replaced with transparent black
  my $out = $work-&gt;difference(other =&gt; $in);
</pre> <h2>SPECIAL EFFECTS</h2> <h3>Drop Shadows</h3>
<p>This can be used for a glow effect as well.</p>
<p>First create a new image, either with an alpha channel (if you want transparency behind the shadow) or without, if you want a background color:</p>

<pre>  my $out = Imager-&gt;new
     (
     xsize =&gt; $shadow_size * 2 + $src-&gt;getwidth,
     ysize =&gt; $shadow_size * 2 + $src-&gt;getheight,
     channels =&gt; 4,
     );
  # fill it with your background color, if you want one
  # $out-&gt;box(filled =&gt; 1, color =&gt; $back_color);
</pre>
<p>Make a work image to render the shadow on:</p>

<pre>  my $shadow_work = Imager-&gt;new
    (
    xsize =&gt; $back-&gt;getwidth,
    ysize =&gt; $back-&gt;getheight,
    channels =&gt; 1,
    );
</pre>
<p>Extract the alpha channel from the source image, first the alpha version:</p>

<pre>  my $alpha = $src-&gt;convert(preset =&gt; &quot;alpha&quot;);
</pre>
<p>and draw that on the work shadow:</p>

<pre>  $shadow_work-&gt;paste
    (
    src =&gt; $slpha,
    left =&gt; $shadow_size,
    top =&gt; $shadow_size,
    );
</pre>
<p>otherwise just draw a box for the non-alpha source:</p>

<pre>  $shadow_work-&gt;box
    (
    filled =&gt; 1,
    color =&gt; [ 255 ],
    xmin =&gt; $shadow_size,
    ymin =&gt; $shadow_size,
    xmax =&gt; $shadow_size + $src-&gt;getwidth() - 1,
    ymax =&gt; $shadow_size + $src-&gt;getheight() - 1,
    );
</pre>
<p>Blur the work shadow:</p>

<pre>  $shadow_work-&gt;filter(type =&gt; &quot;gaussian&quot;, stddev =&gt; $shadow_size);
</pre>
<p>Convert it to an RGB image with alpha:</p>

<pre>  $shadow_work = $shadow_work-&gt;convert
     (
      matrix =&gt; [ [ 0, $red / 255 ],
                   [ 0, $green / 255 ],
                   [ 0, $blue / 255 ],
                   [ 1 ] ]
     );
</pre>
<p>Draw that on the output image:</p>

<pre>  $out-&gt;rubthrough(src =&gt; $shadow_work);
</pre>
<p>Draw our original image on the output image, perhaps with an offset:</p>

<pre>  $out-&gt;rubthrough
    (
    src =&gt; $src,
    tx =&gt; $shadow_size + $x_offset,
    ty =&gt; $shadow_size + $y_offset,
    );
</pre>
<p>See <i>samples/drop_shadow.pl</i> for an example of this recipe.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@develop-help.com&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Files, Imager::Draw.</p>
