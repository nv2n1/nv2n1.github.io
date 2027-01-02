---
title: "Imager::ImageTypes(3)"
name: "imager-imagetypes"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-imagetypes/"
description: "Imager::ImageTypes – image models for Imager"
---

<p>Imager::ImageTypes – image models for Imager</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  $img = Imager-&gt;new(); #  Empty image (size is 0 by 0)
  $img-&gt;open(file=&gt;'lena.png',type=&gt;'png'); # Read image from file
  $img = Imager-&gt;new(xsize=&gt;400, ysize=&gt;300); # RGB data
  $img = Imager-&gt;new(xsize=&gt;400, ysize=&gt;300,  # Grayscale
                     channels=&gt;1);            #
  $img = Imager-&gt;new(xsize=&gt;400, ysize=&gt;300,  # RGB with alpha
                     channels=&gt;4);            #
                                              
  $img = Imager-&gt;new(xsize=&gt;200, ysize=&gt;200,  
                     type=&gt;'paletted');       # paletted image
                                              
  $img = Imager-&gt;new(xsize=&gt;200, ysize=&gt;200,  
                     bits=&gt;16);               # 16 bits/channel rgb
                                              
  $img = Imager-&gt;new(xsize=&gt;200, ysize=&gt;200,  
                     bits=&gt;'double');         # 'double' floating point
                                              #  per channel
  $img-&gt;img_set(xsize=&gt;500, ysize=&gt;500,       # reset the image object
                channels=&gt;4);
  # Example getting information about an Imager object
  print "Image information:\n";
  print "Width:        ", $img-&gt;getwidth(),    "\n";
  print "Height:       ", $img-&gt;getheight(),   "\n";
  print "Channels:     ", $img-&gt;getchannels(), "\n";
  print "Bits/Channel: ", $img-&gt;bits(),        "\n";
  print "Virtual:      ", $img-&gt;virtual() ? "Yes" : "No", "\n";
  my $colorcount = $img-&gt;getcolorcount(maxcolors=&gt;512);
        print "Actual number of colors in image: ";
  print defined($colorcount) ? $colorcount : "&gt;512", "\n";
  print "Type:         ", $img-&gt;type(),        "\n";
  if ($img-&gt;type() eq 'direct') {
    print "Modifiable Channels: ";
    print join " ", map {
      ($img-&gt;getmask() &amp; 1&lt;&lt;$_) ? $_ : ()
    } 0..$img-&gt;getchannels();
    print "\n";
  
  } else {
    # palette info
    my $count = $img-&gt;colorcount;  
    @colors = $img-&gt;getcolors();
    print "Palette size: $count\n";
    my $mx = @colors &gt; 4 ? 4 : 0+@colors;
    print "First $mx entries:\n";
    for (@colors[0..$mx-1]) {
      my @res = $_-&gt;rgba();
      print "(", join(", ", @res[0..$img-&gt;getchannels()-1]), ")\n";
    }
  }
  
  my @tags = $img-&gt;tags();
  if (@tags) {
    print "Tags:\n";
    for(@tags) {
      print shift @$_, ": ", join " ", @$_, "\n";
    }
  } else {
    print "No tags in image\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Imager supports two basic models of image:</p>
<ul> <li>direct color - all samples are stored for every pixel. eg. for an 8-bit/sample RGB image, 24 bits are stored for each pixel.</li> <li>paletted - an index into a table of colors is stored for each pixel.</li>
</ul>
<p>Direct color or paletted images can have 1 to 4 samples per color stored. Imager treats these as follows:</p>
<ul> <li>1 sample per color - gray scale image.</li> <li>2 samples per color - gray scale image with alpha channel, allowing transparency.</li> <li>3 samples per color - RGB image.</li> <li>4 samples per color - RGB image with alpha channel, allowing transparency.</li>
</ul>
<p>Direct color images can have sample sizes of 8-bits per sample, 16-bits per sample or a double precision floating point number per sample (64-bits on many systems).</p>
<p>Paletted images are always 8-bits/sample.</p>
<p>To query an existing image about it's parameters see the bits(), type(), getwidth(), getheight(), getchannels() and virtual() methods.</p>
<p>The coordinate system in Imager has the origin in the upper left corner, see Imager::Draw for details.</p>
<p>The alpha channel when one is present is considered unassociated - ie the color data has not been scaled by the alpha channel. Note that not all code follows this (recent) rule, but will over time.</p> <h3>Creating Imager Objects</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  $img = Imager-&gt;new();
  $img-&gt;read(file=&gt;&quot;alligator.ppm&quot;) or die $img-&gt;errstr;
    </pre> <p>Here new() creates an empty image with width and height of zero. It's only useful for creating an Imager object to call the <b>read()</b> method on later.</p>  <pre>  %opts = (xsize=&gt;300, ysize=&gt;200);
  $img = Imager-&gt;new(%opts); # create direct mode RGBA image
  $img = Imager-&gt;new(%opts, channels=&gt;4); # create direct mode RGBA image
    </pre> <p>You can also read a file from <b>new()</b>:</p>  <pre>  $img = Imager-&gt;new(file =&gt; &quot;someimage.png&quot;);
    </pre> <p>The parameters for new are:</p> </dd>
</dl> <ul> <li>&quot;xsize&quot;, &quot;ysize&quot; - Defines the width and height in pixels of the image. These must be positive. <p>If not supplied then only placeholder object is created, which can be supplied to the read() or img_set() methods.</p> </li> <li>&quot;channels&quot; - The number of channels for the image. Default 3. Valid values are from 1 to 4.</li> <li>&quot;model&quot; - this overrides the value, if any, supplied for &quot;channels&quot;. This can be one of &quot;gray&quot;, &quot;graya&quot;, &quot;rgb&quot; or &quot;rgba&quot;.</li> <li>&quot;bits&quot; - The storage type for samples in the image. Default: 8. Valid values are:</li>
</ul> <ul> <li>8 - One byte per sample. 256 discrete values.</li> <li>16 - 16-bits per sample, 65536 discrete values.</li> <li>&quot;double&quot; - one C double per sample.</li>
</ul> <p>Note: you can use any Imager function on any sample size image.</p>
<p>Paletted images always use 8 bits/sample.</p> <ul> <li>&quot;type&quot; - either 'direct' or 'paletted'. Default: 'direct'. <p>Direct images store color values for each pixel.</p> <p>Paletted images keep a table of up to 256 colors called the palette, each pixel is represented as an index into that table.</p> <p>In most cases when working with Imager you will want to use the &quot;direct&quot; image type.</p> <p>If you draw on a &quot;paletted&quot; image with a color not in the image's palette then Imager will transparently convert it to a &quot;direct&quot; image.</p> </li> <li>&quot;maxcolors&quot; - the maximum number of colors in a paletted image. Default: 256. This must be in the range 1 through 256.</li> <li>&quot;file&quot;, &quot;fh&quot;, &quot;fd&quot;, &quot;callback&quot;, &quot;readcb&quot;, or &quot;io&quot; - specify a file name, filehandle, file descriptor or callback to read image data from. See Imager::Files for details. The typical use is:  <pre>  my $im = Imager-&gt;new(file =&gt; $filename);
    </pre> </li> <li>&quot;filetype&quot; - treated as the file format parameter, as for &quot;type&quot; with the <b>read()</b> method, eg:  <pre>  my $im = Imager-&gt;new(file =&gt; $filename, filetype =&gt; &quot;gif&quot;);
    </pre> <p>In most cases Imager will detect the file's format itself.</p> </li>
</ul> <p>In the simplest case just supply the width and height of the image:</p>

<pre>  # 8 bit/sample, RGB image
  my $img = Imager-&gt;new(xsize =&gt; $width, ysize =&gt; $height);
</pre>
<p>or if you want an alpha channel:</p>

<pre>  # 8 bits/sample, RGBA image
  my $img = Imager-&gt;new(xsize =&gt; $width, ysize =&gt; $height, channels=&gt;4);
</pre>
<p>Note that it <i>is</i> possible for image creation to fail, for example if channels is out of range, or if the image would take too much memory.</p>
<p>To create paletted images, set the 'type' parameter to 'paletted':</p>

<pre>  $img = Imager-&gt;new(xsize=&gt;200, ysize=&gt;200, type=&gt;'paletted');
</pre>
<p>which creates an image with a maximum of 256 colors, which you can change by supplying the &quot;maxcolors&quot; parameter.</p>
<p>For improved color precision you can use the bits parameter to specify 16 bit per channel:</p>

<pre>  $img = Imager-&gt;new(xsize=&gt;200, ysize=&gt;200,
                     channels=&gt;3, bits=&gt;16);
</pre>
<p>or for even more precision:</p>

<pre>  $img = Imager-&gt;new(xsize=&gt;200, ysize=&gt;200,
                     channels=&gt;3, bits=&gt;'double');
</pre>
<p>to get an image that uses a double for each channel.</p>
<p>Note that as of this writing all functions should work on images with more than 8-bits/channel, but many will only work at only 8-bit/channel precision.</p>
<p>If you want an empty Imager object to call the <b>read()</b> method on, just call <b>new()</b> with no parameters:</p>

<pre>  my $img = Imager-&gt;new;
  $img-&gt;read(file=&gt;$filename)
    or die $img-&gt;errstr;
</pre>
<p>Though it's much easier now to just call <b>new()</b> with a &quot;file&quot; parameter:</p>

<pre>  my $img = Imager-&gt;new(file =&gt; $filename)
    or die Imager-&gt;errstr;
</pre>
<p>If none of &quot;xsize&quot;, &quot;ysize&quot;, &quot;file&quot;, &quot;fh&quot;, &quot;fd&quot;, &quot;callback&quot;, &quot;readcb&quot;, &quot;data&quot;, &quot;io&quot; is supplied, and other parameters <i>are</i> supplied &quot;Imager-&gt;new&quot; will return failure rather than returning an empty image object.</p> <dl> 
<dt><b>img_set()</b></dt> 
<dd>img_set destroys the image data in the object and creates a new one with the given dimensions and channels. For a way to convert image data between formats see the convert() method.  <pre>  $img-&gt;img_set(xsize=&gt;500, ysize=&gt;500, channels=&gt;4);
    </pre> <p>This takes exactly the same parameters as the <b>new()</b> method, excluding those for reading from files.</p> </dd>
</dl> <h3>Image Attribute functions</h3>
<p>These return basic attributes of an image object.</p>
<dl> 
<dt><b>getwidth()</b></dt> 
<dd> <pre>  print &quot;Image width: &quot;, $img-&gt;getwidth(), &quot;\n&quot;;
    </pre> <p>The getwidth() method returns the width of the image. This value comes either from new() with &quot;xsize&quot;, &quot;ysize&quot; parameters or from reading data from a file with read(). If called on an image that has no valid data in it like &quot;Imager-&gt;new()&quot; returns, the return value of getwidth() is undef.</p> </dd> 
<dt><b>getheight()</b></dt> 
<dd> <pre>  print &quot;Image height: &quot;, $img-&gt;getheight(), &quot;\n&quot;;
    </pre> <p>Same details apply as for &quot;<b>getwidth()</b>&quot;.</p> </dd> 
<dt><b>getchannels()</b></dt> 
<dd> <pre>  print &quot;Image has &quot;,$img-&gt;getchannels(), &quot; channels\n&quot;;
    </pre> <p>Returns the number of channels in an image.</p> <p>Note: previously the number of channels in an image mapped directly to the color model of the image, ie a 4 channel image was always RGBA. This may change in a future release of Imager.</p> <p>Returns an empty list if the image object is not initialized.</p> </dd> 
<dt><b>colorchannels()</b></dt> 
<dd>Returns the number of color channels. <p>Currently this is always 1 or 3, but may be 0 for some rare images in a future version of Imager.</p> <p>Returns an empty list if the image object is not initialized.</p> </dd> 
<dt><b>colormodel()</b></dt> 
<dd>Returns the color model of the image, including whether there is an alpha channel. <p>By default this is returned as a string, one of &quot;unknown&quot;, &quot;gray&quot;, &quot;graya&quot;, &quot;rgb&quot; or &quot;rgba&quot;.</p> <p>If you call colormodel() with a true numeric parameter:</p>  <pre>  my $model = $img-&gt;colormodel(numeric =&gt; 1);
    </pre> <p>then the color model is returned as a number, mapped as follows:</p>  <pre>  Numeric  String
  -------  ------
      0    unknown
      1    gray
      2    graya
      3    rgb
      4    rgba
    </pre> </dd> 
<dt><b>alphachannel()</b></dt> 
<dd>Returns the channel index of the alpha channel of the image. <p>This is 1 for grayscale images with alpha, 3 for RGB images with alpha and will return &quot;undef&quot; for all other images.</p> <p>Returns an empty list if the image object is not initialized.</p> </dd> 
<dt><b>bits()</b></dt> 
<dd>The <b>bits()</b> method retrieves the number of bits used to represent each channel in a pixel, 8 for a normal image, 16 for 16-bit image and 'double' for a double/channel image.  <pre>  if ($img-&gt;bits eq 8) {
    # fast but limited to 8-bits/sample
  }
  else {
    # slower but more precise
  }
    </pre> <p>Returns an empty list if the image object is not initialized.</p> </dd> 
<dt><b>type()</b></dt> 
<dd>The <b>type()</b> method returns either 'direct' for direct color images or 'paletted' for paletted images.  <pre>  if ($img-&gt;type eq 'paletted') {
    # print the palette
    for my $color ($img-&gt;getcolors) {
      print join(&quot;,&quot;, $color-&gt;rgba), &quot;\n&quot;;
    }
  }
    </pre> <p>Returns an empty list if the image object is not initialized.</p> </dd> 
<dt><b>virtual()</b></dt> 
<dd>The <b>virtual()</b> method returns non-zero if the image contains no actual pixels, for example masked images. <p>This may also be used for non-native Imager images in the future, for example, for an Imager object that draws on an SDL surface.</p> </dd> 
<dt><b>is_bilevel()</b></dt> 
<dd>Tests if the image will be written as a monochrome or bi-level image for formats that support that image organization. <p>In scalar context, returns true if the image is bi-level.</p> <p>In list context returns a list:</p>  <pre>  ($is_bilevel, $zero_is_white) = $img-&gt;is_bilevel;
    </pre> <p>An image is considered bi-level, if all of the following are true:</p> </dd>
</dl> <ul> <li>the image is a paletted image</li> <li>the image has 1 or 3 channels</li> <li>the image has only 2 colors in the palette</li> <li>those 2 colors are black and white, in either order.</li>
</ul> <p>If a real bi-level organization image is ever added to Imager, this function will return true for that too.</p>
<p>Returns an empty list if the image object is not initialized.</p> <h3>Direct Type Images</h3>
<p>Direct images store the color value directly for each pixel in the image.</p>
<dl> 
<dt><b>getmask()</b></dt> 
<dd> <pre>  @rgbanames = qw( red green blue alpha );
  my $mask = $img-&gt;getmask();
  print &quot;Modifiable channels:\n&quot;;
  for (0..$img-&gt;getchannels()-1) {
    print $rgbanames[$_],&quot;\n&quot; if $mask &amp; 1&lt;&lt;$_;
  }
    </pre> <p>getmask() is used to fetch the current channel mask. The mask determines what channels are currently modifiable in the image. The channel mask is an integer value, if the &quot;i-th&quot; least significant bit is set the &quot;i-th&quot; channel is modifiable. eg. a channel mask of 0x5 means only channels 0 and 2 are writable.</p> <p>Channel masks are deprecated.</p> </dd> 
<dt><b>setmask()</b></dt> 
<dd> <pre>  $mask = $img-&gt;getmask();
  $img-&gt;setmask(mask=&gt;8);     # modify alpha only
    ...
  $img-&gt;setmask(mask=&gt;$mask); # restore previous mask
    </pre> <p>setmask() is used to set the channel mask of the image. See &quot;<b>getmask()</b>&quot; for details.</p> <p>Channel masks are deprecated.</p> </dd>
</dl> <h3>Palette Type Images</h3>
<p>Paletted images keep an array of up to 256 colors, and each pixel is stored as an index into that array.</p>
<p>In general you can work with paletted images in the same way as RGB images, except that if you attempt to draw to a paletted image with a color that is not in the image's palette, the image will be converted to an RGB image. This means that drawing on a paletted image with anti-aliasing enabled will almost certainly convert the image to RGB.</p>
<p>Palette management takes place through addcolors(), setcolors(), getcolors() and findcolor():</p>
<dl> 
<dt><b>addcolors()</b></dt> 
<dd>You can add colors to a paletted image with the <b>addcolors()</b> method:  <pre>   my @colors = ( Imager::Color-&gt;new(255, 0, 0), 
                  Imager::Color-&gt;new(0, 255, 0) );
   my $index = $img-&gt;addcolors(colors=&gt;\@colors);
    </pre> <p>The return value is the index of the first color added, or undef if adding the colors would overflow the palette.</p> <p>The only parameter is &quot;colors&quot; which must be a reference to an array of Imager::Color objects.</p> </dd> 
<dt><b>setcolors()</b></dt> 
<dd> <pre>  $img-&gt;setcolors(start=&gt;$start, colors=&gt;\@colors);
    </pre> <p>Once you have colors in the palette you can overwrite them with the setcolors() method: setcolors() returns true on success.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>start - the first index to be set. Default: 0</li> <li>colors - reference to an array of Imager::Color objects.</li>
</ul> 
<dl> 
<dt><b>getcolors()</b></dt> 
<dd>To retrieve existing colors from the palette use the <b>getcolors()</b> method:  <pre>  # get the whole palette
  my @colors = $img-&gt;getcolors();
  # get a single color
  my $color = $img-&gt;getcolors(start=&gt;$index);
  # get a range of colors
  my @colors = $img-&gt;getcolors(start=&gt;$index, count=&gt;$count);
    </pre> </dd> 
<dt><b>findcolor()</b></dt> 
<dd>To quickly find a color in the palette use <b>findcolor()</b>:  <pre>  my $index = $img-&gt;findcolor(color=&gt;$color);
    </pre> <p>which returns undef on failure, or the index of the color.</p> <p>Parameter:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>color - an Imager::Color object.</dd>
</dl> 
<dl> 
<dt><b>colorcount()</b></dt> 
<dd>Returns the number of colors in the image's palette:  <pre>  my $count = $img-&gt;colorcount;
    </pre> </dd> 
<dt><b>maxcolors()</b></dt> 
<dd>Returns the maximum size of the image's palette.  <pre>  my $maxcount = $img-&gt;maxcolors;
    </pre> </dd>
</dl> <h3>Color Distribution</h3>
<dl> 
<dt><b>getcolorcount()</b></dt> 
<dd>Calculates the number of colors in an image. <p>The amount of memory used by this is proportional to the number of colors present in the image, so to avoid using too much memory you can supply a <b>maxcolors()</b> parameter to limit the memory used.</p> <p>Note: <b>getcolorcount()</b> treats the image as an 8-bit per sample image.</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;maxcolors&quot; - the maximum number of colors to return. Default: unlimited.</dd>
</dl> 
<pre>  if (defined($img-&gt;getcolorcount(maxcolors=&gt;512)) {
    print &quot;Less than 512 colors in image\n&quot;;
  }
</pre> <dl> 
<dt><b>getcolorusagehash()</b></dt> 
<dd>Calculates a histogram of colors used by the image.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;maxcolors&quot; - the maximum number of colors to return. Default: unlimited.</dd>
</dl> <p>Returns a reference to a hash where the keys are the raw color as bytes, and the values are the counts for that color.</p>
<p>The alpha channel of the image is ignored. If the image is gray scale then the hash keys will each be a single character.</p>

<pre>  my $colors = $img-&gt;getcolorusagehash;
  my $blue_count = $colors-&gt;{pack(&quot;CCC&quot;, 0, 0, 255)} || 0;
  print &quot;#0000FF used $blue_count times\n&quot;;
</pre> <dl> 
<dt><b>getcolorusage()</b></dt> 
<dd>Calculates color usage counts and returns just the counts.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;maxcolors&quot; - the maximum number of colors to return. Default: unlimited.</dd>
</dl> <p>Returns a list of the color frequencies in ascending order.</p>

<pre>  my @counts = $img-&gt;getcolorusage;
  print &quot;The most common color is used $counts[0] times\n&quot;;
</pre> <h3>Conversion Between Image Types</h3>
<p>Warning: if you draw on a paletted image with colors that aren't in the palette, the image will be internally converted to a normal image.</p>
<dl> 
<dt><b>to_paletted()</b></dt> 
<dd>You can create a new paletted image from an existing image using the <b>to_paletted()</b> method:  <pre> $palimg = $img-&gt;to_paletted(\%opts)
    </pre> <p>where %opts contains the options specified under &quot;Quantization options&quot;.</p>  <pre>  # convert to a paletted image using the web palette
  # use the closest color to each pixel
  my $webimg = $img-&gt;to_paletted({ make_colors =&gt; 'webmap' });
  # convert to a paletted image using a fairly optimal palette
  # use an error diffusion dither to try to reduce the average error
  my $optimag = $img-&gt;to_paletted({ make_colors =&gt; 'mediancut',
                                    translate =&gt; 'errdiff' });
    </pre> </dd> 
<dt><b>to_rgb8()</b></dt> 
<dd>You can convert a paletted image (or any image) to an 8-bit/channel RGB image with:  <pre>  $rgbimg = $img-&gt;to_rgb8;
    </pre> <p>No parameters.</p> </dd> 
<dt><b>to_rgb16()</b></dt> 
<dd>Convert a paletted image (or any image) to a 16-bit/channel RGB image.  <pre>  $rgbimg = $img-&gt;to_rgb16;
    </pre> <p>No parameters.</p> </dd> 
<dt><b>to_rgb_double()</b></dt> 
<dd>Convert a paletted image (or any image) to an double/channel direct color image.  <pre>  $rgbimg = $img-&gt;to_rgb_double;
    </pre> <p>No parameters.</p> </dd> 
<dt><b>masked()</b></dt> 
<dd>Creates a masked image. A masked image lets you create an image proxy object that protects parts of the underlying target image. <p>In the discussion below there are 3 image objects involved:</p> </dd>
</dl> <ul> <li>the masked image - the return value of the <b>masked()</b> method. Any writes to this image are written to the target image, assuming the mask image allows it.</li> <li>the mask image - the image that protects writes to the target image. Supplied as the &quot;mask&quot; parameter to the <b>masked()</b> method.</li> <li>the target image - the image you called the <b>masked()</b> method on. Any writes to the masked image end up on this image.</li>
</ul> <p>In terms of code:</p>

<pre>  $masked = $target-&gt;masked(mask =&gt; $mask);
</pre>
<p>Parameters:</p>
<ul> <li>mask - the mask image. If not supplied then all pixels in the target image are writable. On each write to the masked image, only pixels that have non-zero in channel 0 of the mask image will be written to the original image. Default: none, if not supplied then no masking is done, but the other parameters are still honored.</li> <li>left, top - the offset of writes to the target image. eg. if you attempt to set pixel (x,y) in the masked image, then pixel (x+left, y+top) will be written to in the original image.</li> <li>bottom, right - the bottom right of the area in the target available from the masked image.</li>
</ul> <p>If &quot;left&quot; or &quot;right&quot; is negative, they are counted from the right of the target image.</p>
<p>If &quot;top&quot; or &quot;bottom&quot; is negative, they are counted from the bottom of the target image.</p>
<p>Masked images let you control which pixels are modified in an underlying image. Where the first channel is completely black in the mask image, writes to the underlying image are ignored.</p>
<p>For example, given a base image called $img:</p>

<pre>  my $mask = Imager-&gt;new(xsize=&gt;$img-&gt;getwidth, ysize=&gt;$img-&gt;getheight,
                         channels=&gt;1);
  # ... draw something on the mask
  my $maskedimg = $img-&gt;masked(mask=&gt;$mask);
  # now draw on $maskedimg and it will only draw on areas of $img 
  # where $mask is non-zero in channel 0.
</pre>
<p>You can specify the region of the underlying image that is masked using the left, top, right and bottom options.</p>
<p>If you just want a subset of the image, without masking, just specify the region without specifying a mask. For example:</p>

<pre>  # just work with a 100x100 region of $img
  my $maskedimg = $img-&gt;masked(left =&gt; 100, top=&gt;100,
                               right=&gt;200, bottom=&gt;200);
</pre> <dl> 
<dt><b>make_palette()</b></dt> 
<dd>This doesn't perform an image conversion, but it can be used to construct a common palette for use in several images:  <pre>  my @colors = Imager-&gt;make_palette(\%opts, @images);
    </pre> <p>You must supply at least one image, even if the &quot;make_colors&quot; parameter produces a fixed palette.</p> <p>On failure returns no colors and you can check &quot;Imager-&gt;errstr&quot;.</p> </dd>
</dl> <h3>Tags</h3>
<p>Image tags contain meta-data about the image, ie. information not stored as pixels of the image.</p>
<p>At the perl level each tag has a name or code and a value, which is an integer or an arbitrary string. An image can contain more than one tag with the same name or code, but having more than one tag with the same name is discouraged.</p>
<p>You can retrieve tags from an image using the <b>tags()</b> method, you can get all of the tags in an image, as a list of array references, with the code or name of the tag followed by the value of the tag.</p>
<p>Imager's support for fairly limited, for access to pretty much all image metadata you may want to try Image::ExifTool.</p>
<dl> 
<dt><b>tags()</b></dt> 
<dd>Retrieve tags from the image. <p>With no parameters, retrieves a list array references, each containing a name and value: all tags in the image:</p>  <pre>  # get a list of ( [ name1 =&gt; value1 ], [ name2 =&gt; value2 ] ... )
  my @alltags = $img-&gt;tags;
  print $_-&gt;[0], &quot;:&quot;, $_-&gt;[1], &quot;\n&quot; for @all_tags;
  # or put it in a hash, but this will lose duplicates
  my %alltags = map @$_, $img-&gt;tags;
    </pre> <p>in scalar context this returns the number of tags:</p>  <pre>  my $num_tags = $img-&gt;tags;
    </pre> <p>or you can get all tags values for the given name:</p>  <pre>  my @namedtags = $img-&gt;tags(name =&gt; $name);
    </pre> <p>in scalar context this returns the first tag of that name:</p>  <pre>  my $firstnamed = $img-&gt;tags(name =&gt; $name);
    </pre> <p>or a given code:</p>  <pre>  my @tags = $img-&gt;tags(code=&gt;$code);
    </pre> </dd> 
<dt><b>addtag()</b></dt> 
<dd>You can add tags using the <b>addtag()</b> method, either by name:  <pre>  my $index = $img-&gt;addtag(name=&gt;$name, value=&gt;$value);
    </pre> <p>or by code:</p>  <pre>  my $index = $img-&gt;addtag(code=&gt;$code, value=&gt;$value);
    </pre> <p>Setting tags by &quot;code&quot; is deprecated. If you have a use for this please open an issue.</p> </dd> 
<dt><b>deltag()</b></dt> 
<dd>You can remove tags with the <b>deltag()</b> method, either by index:  <pre>  $img-&gt;deltag(index=&gt;$index);
    </pre> <p>or by name:</p>  <pre>  $img-&gt;deltag(name=&gt;$name);
    </pre> <p>or by code:</p>  <pre>  $img-&gt;deltag(code=&gt;$code);
    </pre> <p>In each case <b>deltag()</b> returns the number of tags deleted.</p> <p>Setting or deleting tags by &quot;code&quot; is deprecated. If you have a use for this please open an issue.</p> </dd> 
<dt><b>settag()</b></dt> 
<dd><b>settag()</b> replaces any existing tags with a new tag. This is equivalent to calling <b>deltag()</b> then <b>addtag()</b>.</dd>
</dl> <h3>Common Tags</h3>
<p>Many tags are only meaningful for one format. GIF looping information is pretty useless for JPEG for example. Thus, many tags are set by only a single reader or used by a single writer. For a complete list of format specific tags see Imager::Files.</p>
<p>Since tags are a relatively new addition their use is not wide spread but eventually we hope to have all the readers for various formats set some standard information.</p>
<ul> <li> <br/> &quot;i_xres&quot;, &quot;i_yres&quot; - The spatial resolution of the image in pixels per inch. If the image format uses a different scale, eg. pixels per meter, then this value is converted. A floating point number stored as a string.  <pre>  # our image was generated as a 300 dpi image
  $img-&gt;settag(name =&gt; 'i_xres', value =&gt; 300);
  $img-&gt;settag(name =&gt; 'i_yres', value =&gt; 300);
  # 100 pixel/cm for a TIFF image
  $img-&gt;settag(name =&gt; 'tiff_resolutionunit', value =&gt; 3); # RESUNIT_CENTIMETER
  # convert to pixels per inch, Imager will convert it back
  $img-&gt;settag(name =&gt; 'i_xres', value =&gt; 100 * 2.54);
  $img-&gt;settag(name =&gt; 'i_yres', value =&gt; 100 * 2.54);
    </pre> </li> <li> <br/> &quot;i_aspect_only&quot; - If this is non-zero then the values in i_xres and i_yres are treated as a ratio only. If the image format does not support aspect ratios then this is scaled so the smaller value is 72 DPI.</li> <li> <br/> &quot;i_incomplete&quot; - If this tag is present then the whole image could not be read. This isn't implemented for all images yet, and may not be.</li> <li> <br/> &quot;i_lines_read&quot; - If &quot;i_incomplete&quot; is set then this tag may be set to the number of scan lines successfully read from the file. This can be used to decide whether an image is worth processing.</li> <li> <br/> i_format - The file format this file was read from.</li> <li> <br/> i_background - used when writing an image with an alpha channel to a file format that doesn't support alpha channels. The &quot;write&quot; method will convert a normal color specification like &quot;#FF0000&quot; into a color object for you, but if you set this as a tag you will need to format it like &quot;color(&quot;<i>red</i>&quot;,&quot;<i>green</i>&quot;,&quot;<i>blue</i>&quot;)&quot;, eg color(255,0,0).</li> <li>&quot;i_comment&quot; - used when reading or writing several image formats. If the format has only one text field it will be read into the &quot;i_comment&quot; tag or written to the file.</li>
</ul> <h3>Quantization options</h3>
<p>These options can be specified when calling &quot;<b>to_paletted()</b>&quot; in Imager::ImageTypes, <b>write_multi()</b> for GIF files, when writing a single image with the &quot;gifquant&quot; option set to &quot;gen&quot;, or for direct calls to <b>i_writegif_gen()</b> and <b>i_writegif_callback()</b>.</p>
<ul> <li>&quot;colors&quot; - An arrayref of colors that are fixed. Note that some color generators will ignore this. If this is supplied it will be filled with the color table generated for the image.</li> <li>&quot;transp&quot; - The type of transparency processing to perform for images with an alpha channel where the output format does not have a proper alpha channel (eg. GIF). This can be any of:</li>
</ul> <ul> <li>&quot;none&quot; - No transparency processing is done. (default)</li> <li>&quot;threshold&quot; - pixels more transparent than &quot;tr_threshold&quot; are rendered as transparent.</li> <li>&quot;errdiff&quot; - An error diffusion dither is done on the alpha channel. Note that this is independent of the translation performed on the color channels, so some combinations may cause undesired artifacts.</li> <li>&quot;ordered&quot; - the ordered dither specified by tr_orddith is performed on the alpha channel.</li>
</ul> <p>This will only be used if the image has an alpha channel, and if there is space in the palette for a transparency color.</p> <ul> <li>&quot;tr_threshold&quot; - the highest alpha value at which a pixel will be made transparent when &quot;transp&quot; is 'threshold'. (0-255, default 127)</li> <li>&quot;tr_errdiff&quot; - The type of error diffusion to perform on the alpha channel when &quot;transp&quot; is &quot;errdiff&quot;. This can be any defined error diffusion type except for custom (see &quot;errdiff&quot; below).</li> <li>&quot;tr_orddith&quot; - The type of ordered dither to perform on the alpha channel when &quot;transp&quot; is 'ordered'. Possible values are:</li>
</ul> <ul> <li>&quot;random&quot; - A semi-random map is used. The map is the same each time.</li> <li>&quot;dot8&quot; - 8x8 dot dither.</li> <li>&quot;dot4&quot; - 4x4 dot dither</li> <li>&quot;hline&quot; - horizontal line dither.</li> <li>&quot;vline&quot; - vertical line dither.</li> <li>&quot;/line&quot;, &quot;slashline&quot; - diagonal line dither</li> <li>&quot;\line&quot;, &quot;backline&quot; - diagonal line dither</li> <li>&quot;tiny&quot; - dot matrix dither (currently the default). This is probably the best for displays (like web pages).</li> <li>&quot;custom&quot; - A custom dither matrix is used - see &quot;tr_map&quot;.</li>
</ul> 
<ul> <li>&quot;tr_map&quot; - When tr_orddith is custom this defines an 8 x 8 matrix of integers representing the transparency threshold for pixels corresponding to each position. This should be a 64 element array where the first 8 entries correspond to the first row of the matrix. Values should be between 0 and 255.</li> <li>&quot;make_colors&quot; - Defines how the quantization engine will build the palette(s). Currently this is ignored if &quot;translate&quot; is &quot;giflib&quot;, but that may change. Possible values are:</li>
</ul> <ul> <li>&quot;none&quot; - only colors supplied in 'colors' are used.</li> <li>&quot;webmap&quot; - the web color map is used (need URL here.)</li> <li>&quot;addi&quot; - The original code for generating the color map (Addi's code) is used.</li> <li>&quot;mediancut&quot; - Uses a median-cut algorithm, faster than &quot;addi&quot;, but not as good a result.</li> <li>&quot;mono&quot;, &quot;monochrome&quot; - a fixed black and white palette, suitable for producing bi-level images (eg. facsimile)</li> <li>&quot;gray&quot;, &quot;gray4&quot;, &quot;gray16&quot; - make fixed gray palette with 256, 4 or 16 entries respectively.</li>
</ul> <p>Other methods may be added in the future.</p> <ul> <li>&quot;colors&quot; - an arrayref containing Imager::Color objects, which represents the starting set of colors to use in translating the images. &quot;webmap&quot; will ignore this. On return the final colors used are copied back into this array (which is expanded if necessary.)</li> <li>&quot;max_colors&quot; - the maximum number of colors to use in the image.</li> <li>&quot;translate&quot; - The method used to translate the RGB values in the source image into the colors selected by make_colors. Note that make_colors is ignored when &quot;translate&quot; is &quot;giflib&quot;. <p>Possible values are:</p> </li>
</ul> <ul> <li>&quot;giflib&quot; - this is a historical equivalent for &quot;closest&quot; that also forces &quot;make_colors&quot; to &quot;mediancut&quot;.</li> <li>&quot;closest&quot; - the closest color available is used.</li> <li>&quot;perturb&quot; - the pixel color is modified by &quot;perturb&quot;, and the closest color is chosen.</li> <li>&quot;errdiff&quot; - an error diffusion dither is performed. If the supplied (or generated) palette contains only grays the source colors are converted to gray before error diffusion is performed.</li>
</ul> <p>It's possible other &quot;translate&quot; values will be added.</p> <dl> 
<dt>•</dt> 
<dd>&quot;errdiff&quot; - The type of error diffusion dither to perform. These values (except for custom) can also be used in tr_errdif.</dd>
</dl> <ul> <li>&quot;floyd&quot; - Floyd-Steinberg dither</li> <li>&quot;jarvis&quot; - Jarvis, Judice and Ninke dither</li> <li>&quot;stucki&quot; - Stucki dither</li> <li>&quot;custom&quot; - custom. If you use this you must also set &quot;errdiff_width&quot;, &quot;errdiff_height&quot; and &quot;errdiff_map&quot;.</li>
</ul> 
<ul> <li>&quot;errdiff_width&quot;, &quot;errdiff_height&quot;, &quot;errdiff_orig&quot;, &quot;errdiff_map&quot; - When &quot;translate&quot; is &quot;errdiff&quot; and &quot;errdiff&quot; is &quot;custom&quot; these define a custom error diffusion map. &quot;errdiff_width&quot; and &quot;errdiff_height&quot; define the size of the map in the arrayref in &quot;errdiff_map&quot;. &quot;errdiff_orig&quot; is an integer which indicates the current pixel position in the top row of the map.</li> <li>&quot;perturb&quot; - When translate is &quot;perturb&quot; this is the magnitude of the random bias applied to each channel of the pixel before it is looked up in the color table.</li>
</ul> <h2>INITIALIZATION</h2>
<p>This documents the Imager initialization function, which you will almost never need to call.</p>
<dl> 
<dt><b>init()</b></dt> 
<dd>This is a function, not a method. <p>This function is a mess, it can take the following named parameters:</p> </dd>
</dl> <ul> <li>&quot;log&quot; - name of a log file to log Imager's actions to. Not all actions are logged, but the debugging memory allocator does log allocations here. Ignored if Imager has been built without logging support. Preferably use the <b>open_log()</b> method instead.</li> <li>&quot;loglevel&quot; - the maximum level of message to log. Default: 1.</li> <li>&quot;warn_obsolete&quot; - if this is non-zero then Imager will warn when you attempt to use obsoleted parameters or functionality. This currently only includes the old GIF output options instead of tags.</li> <li>&quot;t1log&quot; - if non-zero then T1lib will be configured to produce a log file. This will fail if there are any existing T1lib font objects.</li>
</ul> <p>Example:</p>

<pre>  Imager::init(log =&gt; 'trace.log', loglevel =&gt; 9);
</pre> <h2>LOGGING METHODS</h2>
<p>Imager can open an internal log to send debugging information to. This log is extensively used in Imager's tests, but you're unlikely to use it otherwise.</p>
<p>If Imager has been built with logging disabled, the methods fail quietly.</p>
<dl> 
<dt><b>open_log()</b></dt> 
<dd>Open the Imager debugging log file.</dd>
</dl> <ul> <li>&quot;log&quot; - the file name to log to. If this is undef logging information is sent to the standard error stream.</li> <li>&quot;loglevel&quot; the level of logging to produce. Default: 1.</li>
</ul> <p>Returns a true value if the log file was opened successfully.</p>

<pre>  # send debug output to test.log
  Imager-&gt;open_log(log =&gt; &quot;test.log&quot;);
  # send debug output to stderr
  Imager-&gt;open_log();
</pre> <dl> 
<dt><b>close_log()</b></dt> 
<dd>Close the Imager debugging log file and disable debug logging. <p>No parameters.</p>  <pre>  Imager-&gt;close_log();
    </pre> </dd> 
<dt><b>log()</b></dt> 
<dd> <pre> Imager-&gt;log($message)
 Imager-&gt;log($message, $level)
    </pre> <p>This method does not use named parameters.</p> <p>The default for $level is 1.</p> <p>Send a message to the debug log.</p>  <pre>  Imager-&gt;log(&quot;My code got here!&quot;);
    </pre> </dd> 
<dt><b>is_logging()</b></dt> 
<dd>Returns a true value if logging is enabled.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3), <b>Imager::Files</b>(3), <b>Imager::Draw</b>(3), <b>Imager::Color</b>(3), <b>Imager::Fill</b>(3), <b>Imager::Font</b>(3), <b>Imager::Transformations</b>(3), <b>Imager::Engines</b>(3), <b>Imager::Filters</b>(3), <b>Imager::Expr</b>(3), <b>Imager::Matrix2d</b>(3), <b>Imager::Fountain</b>(3)</p>
