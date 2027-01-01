---
title: "GD(3)"
name: "gd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd/"
description: "GD.pm – Interface to Gd Graphics Library"
---

<p>GD.pm – Interface to Gd Graphics Library</p> <h2>SYNOPSIS</h2>
<pre><code>    use GD;
    # create a new image
    $im = GD::Image-&gt;new(100,100);
    # allocate some colors
    $white = $im-&gt;colorAllocate(255,255,255);
    $black = $im-&gt;colorAllocate(0,0,0);       
    $red = $im-&gt;colorAllocate(255,0,0);      
    $blue = $im-&gt;colorAllocate(0,0,255);
    # make the background transparent and interlaced
    $im-&gt;transparent($white);
    $im-&gt;interlaced('true');
    # Put a black frame around the picture
    $im-&gt;rectangle(0,0,99,99,$black);
    # Draw a blue oval
    $im-&gt;arc(50,50,95,75,0,360,$blue);
    # And fill it with red
    $im-&gt;fill(50,50,$red);
    # make sure we are writing to a binary stream
    binmode STDOUT;
    # Convert the image to PNG and print it on standard output
    print $im-&gt;png;</code></pre><h2>DESCRIPTION</h2>
<p><b>GD.pm</b> is a Perl interface to Thomas Boutell's gd graphics library (version 2.01 or higher; see below). GD allows you to create color drawings using a large number of graphics primitives, and emit the drawings as PNG files.</p>
<p>GD defines the following four classes:</p>
<dl> 
<dt>&quot;GD::Image&quot;</dt> 
<dd>An image class, which holds the image data and accepts graphic primitive method calls.</dd> 
<dt>&quot;GD::Font&quot;</dt> 
<dd>A font class, which holds static font information and used for text rendering.</dd> 
<dt>&quot;GD::Polygon&quot;</dt> 
<dd>A simple polygon object, used for storing lists of vertices prior to rendering a polygon into an image.</dd> 
<dt>&quot;GD::Simple&quot;</dt> 
<dd>A &quot;simple&quot; class that simplifies the GD::Image API and then adds a set of object-oriented drawing methods using turtle graphics, simplified font handling, ability to work in polar coordinates, HSV color spaces, and human-readable color names like &quot;lightblue&quot;. Please see GD::Simple for a description of these methods.</dd>
</dl>
<p>A Simple Example:</p>

<pre>        #!/usr/bin/perl
        use GD;
        # create a new image
        $im = GD::Image-&gt;new(100,100);
        # allocate some colors
        $white = $im-&gt;colorAllocate(255,255,255);
        $black = $im-&gt;colorAllocate(0,0,0);       
        $red = $im-&gt;colorAllocate(255,0,0);      
        $blue = $im-&gt;colorAllocate(0,0,255);
        # make the background transparent and interlaced
        $im-&gt;transparent($white);
        $im-&gt;interlaced('true');
        # Put a black frame around the picture
        $im-&gt;rectangle(0,0,99,99,$black);
        # Draw a blue oval
        $im-&gt;arc(50,50,95,75,0,360,$blue);
        # And fill it with red
        $im-&gt;fill(50,50,$red);
        # make sure we are writing to a binary stream
        binmode STDOUT;
        # Convert the image to PNG and print it on standard output
        print $im-&gt;png;
</pre>
<p>Notes:</p>
<dl> 
<dt>1. To create a new, empty image, send a <b>new()</b> message to GD::Image, passing it the width and height of the image you want to create. An image object will be returned. Other class methods allow you to initialize an image from a preexisting JPG, PNG, GD, GD2, XBM or other supported image files.</dt> 
 
<dt>2. Next you will ordinarily add colors to the image's color table. colors are added using a <b>colorAllocate()</b> method call. The three parameters in each call are the red, green and blue (rgb) triples for the desired color. The method returns the index of that color in the image's color table. You should store these indexes for later use.</dt> 
 
<dt>3. Now you can do some drawing! The various graphics primitives are described below. In this example, we do some text drawing, create an oval, and create and draw a polygon.</dt> 
 
<dt>4. Polygons are created with a <b>new()</b> message to GD::Polygon. You can add points to the returned polygon one at a time using the <b>addPt()</b> method. The polygon can then be passed to an image for rendering.</dt> 
 
<dt>5. When you're done drawing, you can convert the image into PNG format by sending it a <b>png()</b> message (or any other supported image format). It will return a (potentially large) scalar value containing the binary data for the image. Ordinarily you will print it out at this point or write it to a file. To ensure portability to platforms that differentiate between text and binary files, be sure to call binmode() on the file you are writing the image to.</dt> 

</dl> <h2>Object Constructors: Creating Images</h2>
<p>See GD::Image for the current list of supported Image formats.</p>
<p>The following class methods allow you to create new GD::Image objects.</p>
<dl> 
<dt><b>$image</b><b> = GD::Image-&gt;new([$width,$height],[$truecolor])</b></dt> 
 
<dt><b>$image</b><b> = GD::Image-&gt;new(*FILEHANDLE)</b></dt> 
 
<dt><b>$image</b><b> = GD::Image-&gt;new($filename)</b></dt> 
 
<dt><b>$image</b><b> = GD::Image-&gt;new($data)</b></dt> 
<dd>The <b>new()</b> method is the main constructor for the GD::Image class. Called with two integer arguments, it creates a new blank image of the specified width and height. For example:  <pre>        $myImage = GD::Image-&gt;new(100,100) || die;
    </pre> <p>This will create an image that is 100 x 100 pixels wide. If you don't specify the dimensions, a default of 64 x 64 will be chosen.</p> <p>The optional third argument, $truecolor, tells <b>new()</b> to create a truecolor GD::Image object. Truecolor images have 24 bits of color data (eight bits each in the red, green and blue channels respectively), allowing for precise photograph-quality color usage. If not specified, the image will use an 8-bit palette for compatibility with older versions of libgd.</p> <p>Alternatively, you may create a GD::Image object based on an existing image by providing an open filehandle, a filename, or the image data itself. The image formats automatically recognized and accepted are: GIF, PNG, JPEG, XBM, XPM, BMP, GD2, TIFF, WEBP, HEIF or AVIF. Other formats, including WBMP, and GD version 1, cannot be recognized automatically at this time, only by filename.</p> <p>If something goes wrong (e.g. insufficient memory), this call will return undef.</p> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;trueColor([0,1])</b></dt> 
<dd>For backwards compatibility with scripts previous versions of GD, new images created from scratch (width, height) are palette based by default. To change this default to create true color images use:  <pre>        GD::Image-&gt;trueColor(1);
    </pre> <p>before creating new images. To switch back to palette based by default, use:</p>  <pre>        GD::Image-&gt;trueColor(0);
    </pre> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newPalette([$width,$height])</b></dt> 
 
<dt><b>$image</b><b> = GD::Image-&gt;newTrueColor([$width,$height])</b></dt> 
<dd>The <b>newPalette()</b> and <b>newTrueColor()</b> methods can be used to explicitly create an palette based or true color image regardless of the current setting of <b>trueColor()</b>.</dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromPng($file, [$truecolor])</b></dt> 
 
<dt><b>$image</b><b> = GD::Image-&gt;newFromPngData($data, [$truecolor])</b></dt> 
<dd>The <b>newFromPng()</b> method will create an image from a PNG file read in through the provided filehandle or file path. The filehandle must previously have been opened on a valid PNG file or pipe. If successful, this call will return an initialized image which you can then manipulate as you please. If it fails, which usually happens if the thing at the other end of the filehandle is not a valid PNG file, the call returns undef. Notice that the call doesn't automatically close the filehandle for you. But it does call binmode(FILEHANDLE) for you, on platforms where this matters. <p>You may use any of the following as the argument:</p>  <pre>  1) a simple filehandle, such as STDIN
  2) a filehandle glob, such as *PNG
  3) a reference to a glob, such as \*PNG
  4) an IO::Handle object
  5) the pathname of a file
    </pre> <p>In the latter case, <b>newFromPng()</b> will attempt to open the file for you and read the PNG information from it.</p>  <pre>  Example1:
  open (PNG,&quot;barnswallow.png&quot;) || die;
  $myImage = GD::Image-&gt;newFromPng(\*PNG) || die;
  close PNG;
  Example2:
  $myImage = GD::Image-&gt;newFromPng('barnswallow.png');
    </pre> <p>To get information about the size and color usage of the information, you can call the image query methods described below. Images created by reading PNG images will be truecolor if the image file itself is truecolor. To force the image to be palette-based, pass a value of 0 in the optional $truecolor argument.</p> <p>The <b>newFromPngData()</b> method will create a new GD::Image initialized with the PNG format <b>data</b> contained in $data.</p> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromJpeg($file, [$truecolor])</b></dt> 
 
<dt><b>$image</b><b> = GD::Image-&gt;newFromJpegData($data, [$truecolor])</b></dt> 
<dd>These methods will create an image from a JPEG file. They work just like <b>newFromPng()</b> and <b>newFromPngData()</b>, and will accept the same filehandle and pathname arguments. <p>Images created by reading JPEG images will always be truecolor. To force the image to be palette-based, pass a value of 0 in the optional $truecolor argument.</p> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromGif($file, [$truecolor])</b></dt> 
 
<dt><b>$image</b><b> = GD::Image-&gt;newFromGifData($data)</b></dt> 
<dd>These methods will create an image from a GIF file. They work just like <b>newFromPng()</b> and <b>newFromPngData()</b>, and will accept the same filehandle and pathname arguments. <p>Images created from GIFs are always 8-bit palette images. To convert to truecolor, you must create a truecolor image and then perform a copy.</p> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromXbm($file, [$truecolor])</b></dt> 
<dd>This works in exactly the same way as &quot;newFromPng&quot;, but reads the contents of an X Bitmap (black &amp; white) file:  <pre>        open (XBM,&quot;coredump.xbm&quot;) || die;
        $myImage = GD::Image-&gt;newFromXbm(\*XBM) || die;
        close XBM;
    </pre> <p>There is no <b>newFromXbmData()</b> function, because there is no corresponding function in the gd library.</p> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromWBMP($file)</b></dt> 
<dd>This works in exactly the same way as &quot;newFromPng&quot;, but reads the contents of a Wireless Application Protocol Bitmap (WBMP) file:  <pre>        open (WBMP,&quot;coredump.wbmp&quot;) || die;
        $myImage = GD::Image-&gt;newFromWBMP(\*WBMP) || die;
        close WBMP;
    </pre> <p>There is no <b>newFromWBMPData()</b> function, because there is no corresponding function in the gd library.</p> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromBmp($file)</b></dt> 
<dd>This works in exactly the same way as &quot;newFromPng&quot;, but reads the contents of a Windows Bitmap (BMP) file:  <pre>        open (BMP,&quot;coredump.bmp&quot;) || die;
        $myImage = GD::Image-&gt;newFromBmp(\*BMP) || die;
        close BMP;
    </pre> <p>There is no <b>newFromBmpData()</b> function, because there is no corresponding function in the gd library.</p> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromGd($file)</b></dt> 
 
<dt><b>$image</b><b> = GD::Image-&gt;newFromGdData($data)</b></dt> 
<dd>NOTE: GD and GD2 support was dropped witn libgd 2.3.2. <p>These methods initialize a GD::Image from a Gd file, filehandle, or data. Gd is Tom Boutell's disk-based storage format, intended for the rare case when you need to read and write the image to disk quickly. It's not intended for regular use, because, unlike PNG or JPEG, no image compression is performed and these files can become <b>BIG</b>.</p>  <pre>        $myImage = GD::Image-&gt;newFromGd(&quot;godzilla.gd&quot;) || die;
        close GDF;
    </pre> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromGd2($file)</b></dt> 
 
<dt><b>$image</b><b> = GD::Image-&gt;newFromGd2Data($data)</b></dt> 
<dd>NOTE: GD and GD2 support was dropped witn libgd 2.3.2. <p>This works in exactly the same way as newFromGd() and newFromGdData, but use the new compressed GD2 image format.</p> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromGd2Part($file,srcX,srcY,width,height)</b></dt> 
<dd>This class method allows you to read in just a portion of a GD2 image file. In addition to a filehandle, it accepts the top-left corner and dimensions (width,height) of the region of the image to read. For example:  <pre>        open (GDF,&quot;godzilla.gd2&quot;) || die;
        $myImage = GD::Image-&gt;newFromGd2Part(\*GDF,10,20,100,100) || die;
        close GDF;
    </pre> <p>This reads a 100x100 square portion of the image starting from position (10,20).</p> </dd> 
<dt><b>$image</b><b> = GD::Image-&gt;newFromXpm($filename)</b></dt> 
<dd>This creates a new GD::Image object starting from a <b>filename</b>. This is unlike the other <b>newFrom()</b> functions because it does not take a filehandle. This difference comes from an inconsistency in the underlying gd library.  <pre>        $myImage = GD::Image-&gt;newFromXpm('earth.xpm') || die;
    </pre> <p>This function is only available if libgd was compiled with XPM support.</p> <p>NOTE: The libgd library is unable to read certain XPM files, returning an all-black image instead.</p> </dd> 
<dt><b>$bool</b><b> = GD::supportsFileType($filename, </b><b>$is_writing</b><b>)</b></dt> 
<dd>This returns a TRUE or FALSE value, if libgd supports reading or when the 2nd argument is 1, if libgd supports writing the given filetype, depending on the filename extension. Only with libgd versions &gt;= gd-2.1.1. <p>Assuming LibGD is compiled with support for these image types, the following extensions are supported:</p>  <pre>    .gif
    .gd, .gd2
    .wbmp
    .bmp
    .xbm
    .tga
    .png
    .jpg, .jpeg
    .tiff, .tif
    .webp
    .heic, .heix
    .avif
    .xpm
    </pre> <p>Filenames are parsed case-insensitively. .avifs is not yet suppurted upstream in libavif.</p> </dd>
</dl> <h2>GD::Image Methods</h2>
<p>Once a GD::Image object is created, you can draw with it, copy it, and merge two images. When you are finished manipulating the object, you can convert it into a standard image file format to output or save to a file.</p> <h3>Image Data Output Methods</h3>
<p>The following methods convert the internal drawing format into standard output file formats.</p>
<dl> 
<dt><b>$pngdata</b><b> = </b><b>$image</b><b>-&gt;png([$compression_level])</b></dt> 
<dd>This returns the image data in PNG format. You can then print it, pipe it to a display program, or write it to a file. Example:  <pre>        $png_data = $myImage-&gt;png;
        open (DISPLAY,&quot;| display -&quot;) || die;
        binmode DISPLAY;
        print DISPLAY $png_data;
        close DISPLAY;
    </pre> <p>Note the use of binmode(). This is crucial for portability to DOSish platforms.</p> <p>The optional $compression_level argument controls the amount of compression to apply to the output PNG image. Values range from 0-9, where 0 means no compression (largest files, highest quality) and 9 means maximum compression (smallest files, worst quality). A compression level of -1 uses the default compression level selected when zlib was compiled on your system, and is the same as calling <b>png()</b> with no argument. Be careful not to confuse this argument with the <b>jpeg()</b> quality argument, which ranges from 0-100 and has the opposite meaning from compression (higher numbers give higher quality).</p> </dd> 
<dt><b>$gifdata</b><b> = </b><b>$image</b><b>-&gt;gifanimbegin([$GlobalCM [, </b><b>$Loops</b><b>]])</b></dt> 
<dd>For libgd version 2.0.33 and higher, this call begins an animated GIF by returning the data that comprises animated gif image file header. After you call this method, call <b>gifanimadd()</b> one or more times to add the frames of the image. Then call <b>gifanimend()</b>. Each frame must be the same width and height. <p>A typical sequence will look like this:</p>  <pre>  my $gifdata = $image-&gt;gifanimbegin;
  $gifdata   .= $image-&gt;gifanimadd;    # first frame
  for (1..100) {
     # make a frame of right size
     my $frame  = GD::Image-&gt;new($image-&gt;getBounds);
     add_frame_data($frame);              # add the data for this frame
     $gifdata   .= $frame-&gt;gifanimadd;     # add frame
  }
  $gifdata   .= $image-&gt;gifanimend;   # finish the animated GIF
  print $gifdata;                     # write animated gif to STDOUT
    </pre> <p>If you do not wish to store the data in memory, you can print it to stdout or a file.</p> <p>The image that you call gifanimbegin on is used to set the image size, color resolution and color map. If argument $GlobalCM is 1, the image color map becomes the GIF89a global color map. If $Loops is given and &gt;= 0, the NETSCAPE2.0 application extension is created, with looping count. Looping count 0 means forever.</p> </dd> 
<dt><b>$gifdata</b><b> = </b><b>$image</b><b>-&gt;gifanimadd([$LocalCM [, </b><b>$LeftOfs</b><b> [, </b><b>$TopOfs</b><b> [, </b><b>$Delay</b><b> [, </b><b>$Disposal</b><b> [, </b><b>$previm</b><b>]]]]]])</b></dt> 
<dd>Returns the data that comprises one animated gif image frame. You can then print it, pipe it to a display program, or write it to a file. With $LeftOfs and $TopOfs you can place this frame in different offset than (0,0) inside the image screen. Delay between the previous frame and this frame is in 1/100s units. Disposal is usually and by default 1. Compression is activated by giving the previous image as a parameter. This function then compares the images and only writes the changed pixels to the new frame in animation. The Disposal parameter for optimized animations must be set to 1, also for the first frame. $LeftOfs and $TopOfs parameters are ignored for optimized frames.</dd> 
<dt><b>$gifdata</b><b> = </b><b>$image</b><b>-&gt;gifanimend()</b></dt> 
<dd>Returns the data for end segment of animated gif file. It always returns string ';'. This string must be printed to an animated gif file after all image frames to properly terminate it according to GIF file syntax. Image object is not used at all in this method.</dd> 
<dt><b>$jpegdata</b><b> = </b><b>$image</b><b>-&gt;jpeg([$quality])</b></dt> 
<dd>This returns the image data in JPEG format. You can then print it, pipe it to a display program, or write it to a file. You may pass an optional quality score to <b>jpeg()</b> in order to control the JPEG quality. This should be an integer between 0 and 100. Higher quality scores give larger files and better image quality. If you don't specify the quality, <b>jpeg()</b> will choose a good default.</dd> 
<dt><b>$gifdata</b><b> = </b><b>$image</b><b>-&gt;gif()</b>.</dt> 
<dd>This returns the image data in GIF format. You can then print it, pipe it to a display program, or write it to a file.</dd> 
<dt><b>$gddata</b><b> = </b><b>$image</b><b>-&gt;gd</b></dt> 
<dd>This returns the image data in GD format. You can then print it, pipe it to a display program, or write it to a file. Example:  <pre>        binmode MYOUTFILE;
        print MYOUTFILE $myImage-&gt;gd;
    </pre> </dd> 
<dt><b>$gd2data</b><b> = </b><b>$image</b><b>-&gt;gd2</b></dt> 
<dd>Same as <b>gd()</b>, except that it returns the data in compressed GD2 format.</dd> 
<dt><b>$bmpdata</b><b> = </b><b>$image</b><b>-&gt;bmp([$compression])</b></dt> 
<dd>This returns the image data in BMP format, which is a Windows Bitmap. If compression is set to 1, it will use RLE compression on the pixel data; otherwise, setting it to 0 (the default) will leave the BMP pixel data uncompressed.</dd> 
<dt><b>$wbmpdata</b><b> = </b><b>$image</b><b>-&gt;wbmp([$foreground])</b></dt> 
<dd>This returns the image data in WBMP format, which is a black-and-white image format. Provide the index of the color to become the foreground color. All other pixels will be considered background.</dd> 
<dt><b>$tiffdata</b><b> = </b><b>$image</b><b>-&gt;tiff()</b></dt> 
<dd>This returns the image data in TIFF format.</dd> 
<dt><b>$webpdata</b><b> = </b><b>$image</b><b>-&gt;webp([$quality])</b></dt> 
<dd>This returns the image data in WEBP format, with the optional quality argument. The default is 80, also chosen by the value -1. A quality value of &gt;= 101 is considered Lossless.</dd> 
<dt><b>$webpdata</b><b> = </b><b>$image</b><b>-&gt;heif([$quality])</b></dt> 
<dd>This returns the truecolor image data in HEIF format, with the optional quality and speed arguments. If truecolor is not set, this fails. The default quality is 80, also chosen by the value -1. A quality value of 200 is considered Lossless.</dd> 
<dt><b>$webpdata</b><b> = </b><b>$image</b><b>-&gt;avif([$quality,$speed])</b></dt> 
<dd>This returns the truecolor image data in AVIF format, with the AVif encoder and 444 chroma, and the optional quality argument. If truecolor is not set, this fails. The default compression quality 1-100 is -1, the default speed 0-10 is 6.</dd> 
<dt><b>$success</b><b> = </b><b>$image</b><b>-&gt;_file($filename)</b></dt> 
<dd>Writes an image to a file in the format indicated by the filename, with libgd versions &gt;= gd-2.1.1. <p>File type is determined by the extension of the file name. See &quot;supportsFiletype&quot; for an overview of the parsing.</p> <p>For file types that require extra arguments, &quot;_file&quot; attempts to use sane defaults:</p>  <pre>  C&lt;gdImageGd2&gt; chunk size = 0, compression is enabled.
  C&lt;gdImageJpeg&gt;        quality = -1 (i.e. the reasonable default)
  C&lt;gdImageWBMP&gt;        foreground is the darkest available color
  C&lt;gdImageWEBP&gt;        quality default
  C&lt;gdImageHEIF&gt;        quality default, codes = HEVC, chroma = 444
  C&lt;gdImageAVIF&gt;        quality default, speed = 6
    </pre> <p>Everything else is called with the two-argument function and so will use the default values.</p> <p>&quot;_file&quot; and the underlying libgd &quot;gdImageFile&quot; has some rudimentary error detection and will return FALSE (0) if a detectable error occurred. However, the image loaders do not normally return their error status so a result of TRUE (1) does **not** mean the file was saved successfully.</p> </dd>
</dl> <h3>Color Control</h3>
<p>These methods allow you to control and manipulate the GD::Image color table for palette, non-truecolor images.</p>
<dl> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;colorAllocate(red,green,blue)</b></dt> 
<dd>This allocates a color with the specified red, green and blue components and returns its index in the color table, if specified. The first color allocated in this way becomes the image's background color. (255,255,255) is white (all pixels on). (0,0,0) is black (all pixels off). (255,0,0) is fully saturated red. (127,127,127) is 50% gray. You can find plenty of examples in /usr/X11/lib/X11/rgb.txt. <p>If no colors are allocated, then this function returns -1.</p> <p>Example:</p>  <pre>        $black = $myImage-&gt;colorAllocate(0,0,0); #background color
        $white = $myImage-&gt;colorAllocate(255,255,255);
        $peachpuff = $myImage-&gt;colorAllocate(255,218,185);
    </pre> </dd> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;colorAllocateAlpha(reg,green,blue,alpha)</b></dt> 
<dd>This allocates a color with the specified red, green, and blue components, plus the specified alpha channel. The alpha value may range from 0 (opaque) to 127 (transparent). The &quot;alphaBlending&quot; function changes the way this alpha channel affects the resulting image.</dd> 
<dt><b>$image</b><b>-&gt;colorDeallocate(colorIndex)</b></dt> 
<dd>This marks the color at the specified index as being ripe for reallocation. The next time colorAllocate is used, this entry will be replaced. You can call this method several times to deallocate multiple colors. There's no function result from this call. <p>Example:</p>  <pre>        $myImage-&gt;colorDeallocate($peachpuff);
        $peachy = $myImage-&gt;colorAllocate(255,210,185);
    </pre> </dd> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;colorClosest(red,green,blue)</b></dt> 
<dd>This returns the index of the color closest in the color table to the red green and blue components specified. If no colors have yet been allocated, then this call returns -1. <p>Example:</p>  <pre>        $apricot = $myImage-&gt;colorClosest(255,200,180);
    </pre> </dd> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;colorClosestAlpha(red,green,blue,alpha)</b></dt> 
<dd>This returns the index of the color closest in the color table to the red green blue and alpha components specified. If no colors have yet been allocated, then this call returns -1. <p>Example:</p>  <pre>        $apricot = $myImage-&gt;colorClosestAlpha(255,200,180,0);
    </pre> </dd> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;colorClosestHWB(red,green,blue)</b></dt> 
<dd>This also attempts to return the color closest in the color table to the red green and blue components specified. It uses a Hue/White/Black color representation to make the selected color more likely to match human perceptions of similar colors. <p>If no colors have yet been allocated, then this call returns -1.</p> <p>Example:</p>  <pre>        $mostred = $myImage-&gt;colorClosestHWB(255,0,0);
    </pre> </dd> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;colorExact(red,green,blue)</b></dt> 
<dd>This returns the index of a color that exactly matches the specified red green and blue components. If such a color is not in the color table, this call returns -1.  <pre>        $rosey = $myImage-&gt;colorExact(255,100,80);
        warn &quot;Everything's coming up roses.\n&quot; if $rosey &gt;= 0;
    </pre> </dd> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;colorExactAlpha(red,green,blue,alpha)</b></dt> 
<dd>This returns the index of a color that exactly matches the specified red green blue and alpha components. If such a color is not in the color table, this call returns -1.  <pre>        $rosey = $myImage-&gt;colorExactAlpha(255,100,80,0);
        warn &quot;Everything's coming up roses.\n&quot; if $rosey &gt;= 0;
    </pre> </dd> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;colorResolve(red,green,blue)</b></dt> 
<dd>This returns the index of a color that exactly matches the specified red green and blue components. If such a color is not in the color table and there is room, then this method allocates the color in the color table and returns its index.  <pre>        $rosey = $myImage-&gt;colorResolve(255,100,80);
        warn &quot;Everything's coming up roses.\n&quot; if $rosey &gt;= 0;
    </pre> </dd> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;colorResolveAlpha(red,green,blue,alpha)</b></dt> 
<dd>This returns the index of a color that exactly matches the specified red green blue and alpha components. If such a color is not in the color table and there is room, then this method allocates the color in the color table and returns its index.  <pre>        $rosey = $myImage-&gt;colorResolveAlpha(255,100,80,0);
        warn &quot;Everything's coming up roses.\n&quot; if $rosey &gt;= 0;
    </pre> </dd> 
<dt><b>$colorsTotal</b><b> = </b><b>$image</b><b>-&gt;colorsTotal</b> <i>object method</i></dt> 
<dd>This returns the total number of colors allocated in the object.  <pre>        $maxColors = $myImage-&gt;colorsTotal;
    </pre> <p>In the case of a TrueColor image, this call will return undef.</p> </dd> 
<dt><b>$index</b><b> = </b><b>$image</b><b>-&gt;getPixel(x,y)</b> <i>object method</i></dt> 
<dd>This returns the color table index underneath the specified point. It can be combined with <b>rgb()</b> to obtain the rgb color underneath the pixel. <p>Example:</p>  <pre>        $index = $myImage-&gt;getPixel(20,100);
        ($r,$g,$b) = $myImage-&gt;rgb($index);
    </pre> </dd> 
<dt><b>($red,$green,$blue) = </b><b>$image</b><b>-&gt;rgb($index)</b></dt> 
<dd>This returns a list containing the red, green and blue components of the specified color index. <p>Example:</p>  <pre>        @RGB = $myImage-&gt;rgb($peachy);
    </pre> </dd> 
<dt><b>($alpha) = </b><b>$image</b><b>-&gt;alpha($index)</b></dt> 
<dd>This returns an item containing the alpha component of the specified color index. <p>Example:</p>  <pre>        @RGB = $myImage-&gt;rgb($peachy);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;transparent($colorIndex)</b></dt> 
<dd>This marks the color at the specified index as being transparent. Portions of the image drawn in this color will be invisible. This is useful for creating paintbrushes of odd shapes, as well as for making PNG backgrounds transparent for displaying on the Web. Only one color can be transparent at any time. To disable transparency, specify -1 for the index. <p>If you call this method without any parameters, it will return the current index of the transparent color, or -1 if none.</p> <p>Example:</p>  <pre>        open(PNG,&quot;test.png&quot;);
        $im = GD::Image-&gt;newFromPng(PNG);
        $white = $im-&gt;colorClosest(255,255,255); # find white
        $im-&gt;transparent($white);
        binmode STDOUT;
        print $im-&gt;png;
    </pre> </dd>
</dl> <h3>Special Colors</h3>
<p>GD implements a number of special colors that can be used to achieve special effects. They are constants defined in the GD:: namespace, but automatically exported into your namespace when the GD module is loaded.</p>
<dl> 
<dt><b>$image</b><b>-&gt;setBrush($image)</b></dt> 
<dd>You can draw lines and shapes using a brush pattern. Brushes are just palette, not TrueColor, images that you can create and manipulate in the usual way. When you draw with them, their contents are used for the color and shape of the lines. <p>To make a brushed line, you must create or load the brush first, then assign it to the image using <b>setBrush()</b>. You can then draw in that with that brush using the <b>gdBrushed</b> special color. It's often useful to set the background of the brush to transparent so that the non-colored parts don't overwrite other parts of your image.</p> <p>Example:</p>  <pre>        # Create a brush at an angle
        $diagonal_brush = GD::Image-&gt;new(5,5);
        $white = $diagonal_brush-&gt;colorAllocate(255,255,255);
        $black = $diagonal_brush-&gt;colorAllocate(0,0,0);
        $diagonal_brush-&gt;transparent($white);
        $diagonal_brush-&gt;line(0,4,4,0,$black); # NE diagonal
        # Set the brush
        $myImage-&gt;setBrush($diagonal_brush);
        
        # Draw a circle using the brush
        $myImage-&gt;arc(50,50,25,25,0,360,gdBrushed);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;setThickness($thickness)</b></dt> 
<dd>Lines drawn with <b>line()</b>, <b>rectangle()</b>, <b>arc()</b>, and so forth are 1 pixel thick by default. Call <b>setThickness()</b> to change the line drawing width.</dd> 
<dt><b>$image</b><b>-&gt;setStyle(@colors)</b></dt> 
<dd>Styled lines consist of an arbitrary series of repeated colors and are useful for generating dotted and dashed lines. To create a styled line, use <b>setStyle()</b> to specify a repeating series of colors. It accepts an array consisting of one or more color indexes. Then draw using the <b>gdStyled</b> special color. Another special color, <b>gdTransparent</b> can be used to introduce holes in the line, as the example shows. <p>Example:</p>  <pre>        # Set a style consisting of 4 pixels of yellow,
        # 4 pixels of blue, and a 2 pixel gap
        $myImage-&gt;setStyle($yellow,$yellow,$yellow,$yellow,
                           $blue,$blue,$blue,$blue,
                           gdTransparent,gdTransparent);
        $myImage-&gt;arc(50,50,25,25,0,360,gdStyled);
    </pre> <p>To combine the &quot;gdStyled&quot; and &quot;gdBrushed&quot; behaviors, you can specify &quot;gdStyledBrushed&quot;. In this case, a pixel from the current brush pattern is rendered wherever the color specified in <b>setStyle()</b> is neither gdTransparent nor 0.</p> </dd> 
<dt><b>gdTiled</b></dt> 
<dd>Draw filled shapes and flood fills using a pattern. The pattern is just another image. The image will be tiled multiple times in order to fill the required space, creating wallpaper effects. You must call &quot;setTile&quot; in order to define the particular tile pattern you'll use for drawing when you specify the gdTiled color. details.</dd> 
<dt><b>gdStyled</b></dt> 
<dd>The gdStyled color is used for creating dashed and dotted lines. A styled line can contain any series of colors and is created using the <b>setStyled()</b> command.</dd> 
<dt><b>gdAntiAliased</b></dt> 
<dd>The &quot;gdAntiAliased&quot; color is used for drawing lines with antialiasing turned on. Antialiasing will blend the jagged edges of lines with the background, creating a smoother look. The actual color drawn is set with <b>setAntiAliased()</b>.</dd> 
<dt><b>$image</b><b>-&gt;setAntiAliased($color)</b></dt> 
<dd>&quot;Antialiasing&quot; is a process by which jagged edges associated with line drawing can be reduced by blending the foreground color with an appropriate percentage of the background, depending on how much of the pixel in question is actually within the boundaries of the line being drawn. All line-drawing methods, such as <b>line()</b> and polygon, will draw antialiased lines if the special &quot;color&quot; <b>gdAntiAliased</b> is used when calling them. <p><b>setAntiAliased()</b> is used to specify the actual foreground color to be used when drawing antialiased lines. You may set any color to be the foreground, however as of libgd version 2.0.12 an alpha channel component is not supported.</p> <p>Antialiased lines can be drawn on both truecolor and palette-based images. However, attempts to draw antialiased lines on highly complex palette-based backgrounds may not give satisfactory results, due to the limited number of colors available in the palette. Antialiased line-drawing on simple backgrounds should work well with palette-based images; otherwise create or fetch a truecolor image instead. When using palette-based images, be sure to allocate a broad spectrum of colors in order to have sufficient colors for the antialiasing to use.</p> </dd> 
<dt><b>$image</b><b>-&gt;setAntiAliasedDontBlend($color,[$flag])</b></dt> 
<dd>Normally, when drawing lines with the special <b>gdAntiAliased</b> &quot;color,&quot; blending with the background to reduce jagged edges is the desired behavior. However, when it is desired that lines not be blended with one particular color when it is encountered in the background, the <b>setAntiAliasedDontBlend()</b> method can be used to indicate the special color that the foreground should stand out more clearly against. <p>Once turned on, you can turn this feature off by calling <b>setAntiAliasedDontBlend()</b> with a second argument of 0:</p>  <pre>  $image-&gt;setAntiAliasedDontBlend($color,0);
    </pre> </dd>
</dl> <h3>Drawing Commands</h3>
<p>These methods allow you to draw lines, rectangles, and ellipses, as well as to perform various special operations like flood-fill.</p>
<dl> 
<dt><b>$image</b><b>-&gt;setPixel($x,$y,$color)</b></dt> 
<dd>This sets the pixel at (x,y) to the specified color index. No value is returned from this method. The coordinate system starts at the upper left at (0,0) and gets larger as you go down and to the right. You can use a real color, or one of the special colors gdBrushed, gdStyled and gdStyledBrushed can be specified. <p>Example:</p>  <pre>        # This assumes $peach already allocated
        $myImage-&gt;setPixel(50,50,$peach);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;line($x1,$y1,$x2,$y2,$color)</b></dt> 
<dd>This draws a line from (x1,y1) to (x2,y2) of the specified color. You can use a real color, or one of the special colors gdBrushed, gdStyled and gdStyledBrushed. <p>Example:</p>  <pre>        # Draw a diagonal line using the currently defined
        # paintbrush pattern.
        $myImage-&gt;line(0,0,150,150,gdBrushed);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;dashedLine($x1,$y1,$x2,$y2,$color)</b></dt> 
<dd>DEPRECATED: The libgd library provides this method solely for backward compatibility with libgd version 1.0, and there have been reports that it no longer works as expected. Please use the <b>setStyle()</b> and gdStyled methods as described below. <p>This draws a dashed line from (x1,y1) to (x2,y2) in the specified color. A more powerful way to generate arbitrary dashed and dotted lines is to use the <b>setStyle()</b> method described below and to draw with the special color gdStyled.</p> <p>Example:</p>  <pre>        $myImage-&gt;dashedLine(0,0,150,150,$blue);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;rectangle($x1,$y1,$x2,$y2,$color)</b></dt> 
<dd>This draws a rectangle with the specified color. (x1,y1) and (x2,y2) are the upper left and lower right corners respectively. Both real color indexes and the special colors gdBrushed, gdStyled and gdStyledBrushed are accepted. <p>Example:</p>  <pre>        $myImage-&gt;rectangle(10,10,100,100,$rose);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;filledRectangle($x1,$y1,$x2,$y2,$color)</b> =item <b></b><b>$image</b><b>-&gt;setTile($otherimage)</b></dt> 
<dd>This draws a rectangle filled with the specified color. You can use a real color, or the special fill color gdTiled to fill the polygon with a pattern. <p>Example:</p>  <pre>        # read in a fill pattern and set it
        $tile = GD::Image-&gt;newFromPng('happyface.png');
        $myImage-&gt;setTile($tile); 
        # draw the rectangle, filling it with the pattern
        $myImage-&gt;filledRectangle(10,10,150,200,gdTiled);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;openPolygon($polygon,$color)</b></dt> 
<dd>This draws a polygon with the specified color. The polygon must be created first (see below). The polygon must have at least three vertices. If the last vertex doesn't close the polygon, the method will close it for you. Both real color indexes and the special colors gdBrushed, gdStyled and gdStyledBrushed can be specified. <p>Example:</p>  <pre>        $poly = GD::Polygon-&gt;new;
        $poly-&gt;addPt(50,0);
        $poly-&gt;addPt(99,99);
        $poly-&gt;addPt(0,99);
        $myImage-&gt;openPolygon($poly,$blue);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;unclosedPolygon($polygon,$color)</b></dt> 
<dd>This draws a sequence of connected lines with the specified color, without connecting the first and last point to a closed polygon. The polygon must be created first (see below). The polygon must have at least three vertices. Both real color indexes and the special colors gdBrushed, gdStyled and gdStyledBrushed can be specified. <p>You need libgd 2.0.33 or higher to use this feature.</p> <p>Example:</p>  <pre>        $poly = GD::Polygon-&gt;new;
        $poly-&gt;addPt(50,0);
        $poly-&gt;addPt(99,99);
        $poly-&gt;addPt(0,99);
        $myImage-&gt;unclosedPolygon($poly,$blue);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;filledPolygon($poly,$color)</b></dt> 
<dd>This draws a polygon filled with the specified color. You can use a real color, or the special fill color gdTiled to fill the polygon with a pattern. <p>Example:</p>  <pre>        # make a polygon
        $poly = GD::Polygon-&gt;new;
        $poly-&gt;addPt(50,0);
        $poly-&gt;addPt(99,99);
        $poly-&gt;addPt(0,99);
        # draw the polygon, filling it with a color
        $myImage-&gt;filledPolygon($poly,$peachpuff);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;ellipse($cx,$cy,$width,$height,$color)</b></dt> 
 
<dt><b>$image</b><b>-&gt;filledEllipse($cx,$cy,$width,$height,$color)</b></dt> 
<dd>These <b>methods()</b> draw ellipses. ($cx,$cy) is the center of the arc, and ($width,$height) specify the ellipse width and height, respectively. <b>filledEllipse()</b> is like <b>Ellipse()</b> except that the former produces filled versions of the ellipse.</dd> 
<dt><b>$image</b><b>-&gt;arc($cx,$cy,$width,$height,$start,$end,$color)</b></dt> 
<dd>This draws arcs and ellipses. (cx,cy) are the center of the arc, and (width,height) specify the width and height, respectively. The portion of the ellipse covered by the arc are controlled by start and end, both of which are given in degrees from 0 to 360. Zero is at the right end of the ellipse, and angles increase clockwise. To specify a complete ellipse, use 0 and 360 as the starting and ending angles. To draw a circle, use the same value for width and height. <p>You can specify a normal color or one of the special colors <b>gdBrushed</b>, <b>gdStyled</b>, or <b>gdStyledBrushed</b>.</p> <p>Example:</p>  <pre>        # draw a semicircle centered at 100,100
        $myImage-&gt;arc(100,100,50,50,0,180,$blue);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;filledArc($cx,$cy,$width,$height,$start,$end,$color [,$arc_style])</b></dt> 
<dd>This method is like <b>arc()</b> except that it colors in the pie wedge with the selected color. $arc_style is optional. If present it is a bitwise OR of the following constants:  <pre>  gdArc           connect start &amp; end points of arc with a rounded edge
  gdChord         connect start &amp; end points of arc with a straight line
  gdPie           synonym for gdChord
  gdNoFill        outline the arc or chord
  gdEdged         connect beginning and ending of the arc to the center
    </pre> <p>gdArc and gdChord are mutually exclusive. gdChord just connects the starting and ending angles with a straight line, while gdArc produces a rounded edge. gdPie is a synonym for gdArc. gdNoFill indicates that the arc or chord should be outlined, not filled. gdEdged, used together with gdNoFill, indicates that the beginning and ending angles should be connected to the center; this is a good way to outline (rather than fill) a &quot;pie slice.&quot;</p> <p>Example:</p>  <pre>  $image-&gt;filledArc(100,100,50,50,0,90,$blue,gdEdged|gdNoFill);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;fill($x,$y,$color)</b></dt> 
<dd>This method flood-fills regions with the specified color. The color will spread through the image, starting at point (x,y), until it is stopped by a pixel of a different color from the starting pixel (this is similar to the &quot;paintbucket&quot; in many popular drawing toys). You can specify a normal color, or the special color gdTiled, to flood-fill with patterns. <p>Example:</p>  <pre>        # Draw a rectangle, and then make its interior blue
        $myImage-&gt;rectangle(10,10,100,100,$black);
        $myImage-&gt;fill(50,50,$blue);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;fillToBorder($x,$y,$bordercolor,$color)</b></dt> 
<dd>Like &quot;fill&quot;, this method flood-fills regions with the specified color, starting at position (x,y). However, instead of stopping when it hits a pixel of a different color than the starting pixel, flooding will only stop when it hits the color specified by bordercolor. You must specify a normal indexed color for the bordercolor. However, you are free to use the gdTiled color for the fill. <p>Example:</p>  <pre>        # This has the same effect as the previous example
        $myImage-&gt;rectangle(10,10,100,100,$black);
        $myImage-&gt;fillToBorder(50,50,$black,$blue);
    </pre> </dd>
</dl> <h3>Image Copying Commands</h3>
<p>Two methods are provided for copying a rectangular region from one image to another. One method copies a region without resizing it. The other allows you to stretch the region during the copy operation.</p>
<p>With either of these methods it is important to know that the routines will attempt to flesh out the destination image's color table to match the colors that are being copied from the source. If the destination's color table is already full, then the routines will attempt to find the best match, with varying results.</p>
<dl> 
<dt><b>$image</b><b>-&gt;copy($sourceImage,$dstX,$dstY,$srcX,$srcY,$width,$height)</b></dt> 
<dd>This is the simplest of the several copy operations, copying the specified region from the source image to the destination image (the one performing the method call). (srcX,srcY) specify the upper left corner of a rectangle in the source image, and (width,height) give the width and height of the region to copy. (dstX,dstY) control where in the destination image to stamp the copy. You can use the same image for both the source and the destination, but the source and destination regions must not overlap or strange things will happen. <p>Example:</p>  <pre>        $myImage = GD::Image-&gt;new(100,100);
        ... various drawing stuff ...
        $srcImage = GD::Image-&gt;new(50,50);
        ... more drawing stuff ...
        # copy a 25x25 pixel region from $srcImage to
        # the rectangle starting at (10,10) in $myImage
        $myImage-&gt;copy($srcImage,10,10,0,0,25,25);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;clone()</b></dt> 
<dd>Make a copy of the image and return it as a new object. The new image will look identical. However, it may differ in the size of the color palette and other nonessential details. <p>Example:</p>  <pre>        $myImage = GD::Image-&gt;new(100,100);
        ... various drawing stuff ...
        $copy = $myImage-&gt;clone;
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;copyMerge($sourceImage,$dstX,$dstY,</b></dt> 
<dd><b>				</b><b>$srcX</b><b>,$srcY,$width,$height,$percent)</b> <p>This copies the indicated rectangle from the source image to the destination image, merging the colors to the extent specified by percent (an integer between 0 and 100). Specifying 100% has the same effect as <b>copy()</b> -- replacing the destination pixels with the source image. This is most useful for highlighting an area by merging in a solid rectangle.</p> <p>Example:</p>  <pre>        $myImage = GD::Image-&gt;new(100,100);
        ... various drawing stuff ...
        $redImage = GD::Image-&gt;new(50,50);
        ... more drawing stuff ...
        # copy a 25x25 pixel region from $srcImage to
        # the rectangle starting at (10,10) in $myImage, merging 50%
        $myImage-&gt;copyMerge($srcImage,10,10,0,0,25,25,50);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;copyMergeGray($sourceImage,$dstX,$dstY,</b></dt> 
<dd><b>				</b><b>$srcX</b><b>,$srcY,$width,$height,$percent)</b> <p>This is identical to <b>copyMerge()</b> except that it preserves the hue of the source by converting all the pixels of the destination rectangle to grayscale before merging.</p> </dd> 
<dt><b>$image</b><b>-&gt;copyResized($sourceImage,$dstX,$dstY,</b></dt> 
<dd><b>				</b><b>$srcX</b><b>,$srcY,$destW,$destH,$srcW,$srcH)</b> <p>This method is similar to <b>copy()</b> but allows you to choose different sizes for the source and destination rectangles. The source and destination rectangle's are specified independently by (srcW,srcH) and (destW,destH) respectively. <b>copyResized()</b> will stretch or shrink the image to accommodate the size requirements.</p> <p>Example:</p>  <pre>        $myImage = GD::Image-&gt;new(100,100);
        ... various drawing stuff ...
        $srcImage = GD::Image-&gt;new(50,50);
        ... more drawing stuff ...
        # copy a 25x25 pixel region from $srcImage to
        # a larger rectangle starting at (10,10) in $myImage
        $myImage-&gt;copyResized($srcImage,10,10,0,0,50,50,25,25);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;copyResampled($sourceImage,$dstX,$dstY,</b></dt> 
<dd><b>				</b><b>$srcX</b><b>,$srcY,$destW,$destH,$srcW,$srcH)</b> <p>This method is similar to <b>copyResized()</b> but provides &quot;smooth&quot; copying from a large image to a smaller one, using a weighted average of the pixels of the source area rather than selecting one representative pixel. This method is identical to <b>copyResized()</b> when the destination image is a palette image.</p> </dd> 
<dt><b>$image</b><b>-&gt;copyRotated($sourceImage,$dstX,$dstY,</b></dt> 
<dd><b>				</b><b>$srcX</b><b>,$srcY,$width,$height,$angle)</b> <p>Like <b>copyResized()</b> but the $angle argument specifies an arbitrary amount to rotate the image counter clockwise (in degrees). In addition, $dstX and $dstY species the <b>center</b> of the destination image, and not the top left corner.</p> </dd> 
<dt><b>$image</b><b>-&gt;trueColorToPalette([$dither], [$colors])</b></dt> 
<dd>This method converts a truecolor image to a palette image. The code for this function was originally drawn from the Independent JPEG Group library code, which is excellent. The code has been modified to preserve as much alpha channel information as possible in the resulting palette, in addition to preserving colors as well as possible. This does not work as well as might be hoped. It is usually best to simply produce a truecolor output image instead, which guarantees the highest output quality. Both the dithering (0/1, default=0) and maximum number of colors used (&lt;=256, default = gdMaxColors) can be specified.</dd> 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;createPaletteFromTrueColor([$dither], [$colors])</b></dt> 
<dd>Creates a new palette image from a truecolor image. Same as above, but returns a new image. <p>Don't use these function -- write real truecolor PNGs and JPEGs. The disk space gain of conversion to palette is not great (for small images it can be negative) and the quality loss is ugly.</p> </dd> 
<dt><b>$error</b><b> = </b><b>$image</b><b>-&gt;colorMatch($otherimage)</b></dt> 
<dd>Bring the palette colors in $otherimage to be closer to truecolor $image. A negative return value is a failure.  <pre>  -1 image must be True Color
  -2 otherimage must be indexed
  -3 the images are meant to be the same dimensions
  -4 At least 1 color in otherimage must be allocated
    </pre> <p>This method is only available with libgd &gt;= 2.1.0</p> </dd> 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;neuQuant($maxcolor=256,$samplefactor=5)</b></dt> 
<dd>Creates a new palette image from a truecolor image.</dd>
</dl> <dl> 
<dt>samplefactor	The quantization precision between 1 (highest quality) and 10 (fastest).</dt> 
 
<dt>maxcolor	The number of desired palette entries.</dt> 

</dl> <p>This is the same as createPaletteFromTrueColor with the quantization method GD_QUANT_NEUQUANT. This does not support dithering. This method is only available with libgd &gt;= 2.1.0</p> <h3>Image Transformation Commands</h3>
<p>Gd provides these simple image transformations, non-interpolated.</p>
<dl> 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;copyRotate90()</b></dt> 
 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;copyRotate180()</b></dt> 
 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;copyRotate270()</b></dt> 
 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;copyFlipHorizontal()</b></dt> 
 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;copyFlipVertical()</b></dt> 
 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;copyTranspose()</b></dt> 
 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;copyReverseTranspose()</b></dt> 
<dd>These methods can be used to rotate, flip, or transpose an image. The result of the method is a copy of the image.</dd> 
<dt><b>$image</b><b>-&gt;rotate180()</b></dt> 
 
<dt><b>$image</b><b>-&gt;flipHorizontal()</b></dt> 
 
<dt><b>$image</b><b>-&gt;flipVertical()</b></dt> 
<dd>These methods are similar to the copy* versions, but instead modify the image in place.</dd>
</dl> <h3>Image Interpolation Methods</h3>
<p>Since libgd 2.1.0 there are better transformation methods, with these interpolation methods:</p>

<pre>  GD_BELL                - Bell
  GD_BESSEL              - Bessel
  GD_BILINEAR_FIXED      - fixed point bilinear
  GD_BICUBIC             - Bicubic
  GD_BICUBIC_FIXED       - fixed point bicubic integer
  GD_BLACKMAN            - Blackman
  GD_BOX                 - Box
  GD_BSPLINE             - BSpline
  GD_CATMULLROM          - Catmullrom
  GD_GAUSSIAN            - Gaussian
  GD_GENERALIZED_CUBIC   - Generalized cubic
  GD_HERMITE             - Hermite
  GD_HAMMING             - Hamming
  GD_HANNING             - Hannig
  GD_MITCHELL            - Mitchell
  GD_NEAREST_NEIGHBOUR   - Nearest neighbour interpolation
  GD_POWER               - Power
  GD_QUADRATIC           - Quadratic
  GD_SINC                - Sinc
  GD_TRIANGLE            - Triangle
  GD_WEIGHTED4           - 4 pixels weighted bilinear interpolation
  GD_LINEAR              - bilinear interpolation
</pre>
<dl> 
<dt><b>$image</b><b>-&gt;interpolationMethod( [$method] )</b></dt> 
<dd>Gets or sets the interpolation methods for all subsequent interpolations. See above for the valid values. Only available since libgd 2.2.0</dd> 
<dt><b>$image</b><b>-&gt;copyScaleInterpolated( width, height )</b></dt> 
<dd>Returns a copy, using interpolation.</dd> 
<dt><b>$image</b><b>-&gt;copyRotateInterpolated( angle, bgcolor )</b></dt> 
<dd>Returns a copy, using interpolation.</dd>
</dl> <h3>Image Filter Commands</h3>
<p>Gd also provides some common image filters, they modify the image in place and return TRUE if modified or FALSE if not. Most of them need libgd &gt;= 2.1.0, with older versions those functions are undefined.</p>
<dl> 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;scatter($sub, </b><b>$plus</b><b>)</b></dt> 
<dd>if $sub and $plus are 0, nothing is changed, TRUE is returned. if $sub &gt;= $plus, nothing is changed, FALSE is returned. else random pixels are changed.</dd> 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;scatterColor($sub, </b><b>$plus</b><b>, </b><b>@colors</b><b>)</b></dt> 
<dd>Similar to scatter, but using the given array of colors, i.e. palette indices.</dd> 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;pixelate($blocksize, </b><b>$mode</b><b>)</b></dt> 
<dd>if $blocksize &lt;= 0, nothing is changed, FALSE is returned. if $blocksize == 1, nothing is changed, TRUE is returned. else the following modes are observed: <br/> GD_PIXELATE_UPPERLEFT <br/> GD_PIXELATE_AVERAGE</dd> 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;negate()</b></dt> 
 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;grayscale()</b></dt> 
 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;brightness($add)</b></dt> 
<dd>$add: -255..255</dd> 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;contrast($contrast)</b></dt> 
<dd>$contrast: a double value. The contrast adjustment value. Negative values increase, positive values decrease the contrast. The larger the absolute value, the stronger the effect.</dd> 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;color($red,$green,$blue,$alpha)</b></dt> 
<dd>Change channel values of an image.  <pre>  $red   - The value to add to the red channel of all pixels.
  $green - The value to add to the green channel of all pixels.
  $blue  - The value to add to the blue channel of all pixels.
  $alpha - The value to add to the alpha channel of all pixels.
    </pre> </dd> 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;selectiveBlur()</b></dt> 
 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;edgeDetectQuick()</b></dt> 
 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;gaussianBlur()</b></dt> 
 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;emboss()</b></dt> 
 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;meanRemoval()</b></dt> 
 
<dt><b>$ok</b><b> = </b><b>$image</b><b>-&gt;smooth($weight)</b></dt> 
 
<dt><b>$image</b><b> = </b><b>$sourceImage</b><b>-&gt;copyGaussianBlurred($radius, </b><b>$sigma</b><b>)</b></dt> 
<dd>$radius: int, the blur radius (*not* diameter--range is 2*radius + 1) a radius, not a diameter so a radius of 2 (for example) will blur across a region 5 pixels across (2 to the center, 1 for the center itself and another 2 to the other edge). <p>$sigma: the sigma value or a value &lt;= 0.0 to use the computed default. represents the &quot;fatness&quot; of the curve (lower == fatter).</p> <p>The result is always truecolor.</p> </dd>
</dl> <h3>Character and String Drawing</h3>
<p>GD allows you to draw characters and strings, either in normal horizontal orientation or rotated 90 degrees. These routines use a GD::Font object, described in more detail below. There are four built-in monospaced fonts, available in the global variables <b>gdGiantFont</b>, <b>gdLargeFont</b>, <b>gdMediumBoldFont</b>, <b>gdSmallFont</b> and <b>gdTinyFont</b>.</p>
<p>In addition, you can use the <b>load()</b> method to load GD-formatted bitmap font files at runtime. You can create these bitmap files from X11 BDF-format files using the bdf2gd.pl script, which should have been installed with GD (see the bdf_scripts directory if it wasn't). The format happens to be identical to the old-style MSDOS bitmap &quot;.fnt&quot; files, so you can use one of those directly if you happen to have one.</p>
<p>For writing proportional scalable fonts, GD offers the <b>stringFT()</b> method, which allows you to load and render any TrueType font on your system.</p>
<dl> 
<dt><b>$image</b><b>-&gt;string($font,$x,$y,$string,$color)</b></dt> 
<dd>This method draws a string starting at position (x,y) in the specified font and color. Your choices of fonts are gdSmallFont, gdMediumBoldFont, gdTinyFont, gdLargeFont and gdGiantFont. <p>Example:</p>  <pre>        $myImage-&gt;string(gdSmallFont,2,10,&quot;Peachy Keen&quot;,$peach);
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;stringUp($font,$x,$y,$string,$color)</b></dt> 
<dd>Just like the previous call, but draws the text rotated counterclockwise 90 degrees.</dd> 
<dt><b>$image</b><b>-&gt;char($font,$x,$y,$char,$color)</b></dt> 
 
<dt><b>$image</b><b>-&gt;charUp($font,$x,$y,$char,$color)</b></dt> 
<dd>These methods draw single characters at position (x,y) in the specified font and color. They're carry-overs from the C interface, where there is a distinction between characters and strings. Perl is insensible to such subtle distinctions.</dd> 
<dt>$font = <b>GD::Font-&gt;load($fontfilepath)</b></dt> 
<dd>This method dynamically loads a font file, returning a font that you can use in subsequent calls to drawing methods. For example:  <pre>   my $courier = GD::Font-&gt;load('./courierR12.fnt') or die &quot;Can't load font&quot;;
   $image-&gt;string($courier,2,10,&quot;Peachy Keen&quot;,$peach);
    </pre> <p>Font files must be in GD binary format, as described above.</p> </dd> 
<dt><b>@bounds</b><b> = </b><b>$image</b><b>-&gt;stringFT($fgcolor,$fontname,$ptsize,$angle,$x,$y,$string)</b></dt> 
 
<dt><b>@bounds</b><b> = GD::Image-&gt;stringFT($fgcolor,$fontname,$ptsize,$angle,$x,$y,$string)</b></dt> 
 
<dt><b>@bounds</b><b> = </b><b>$image</b><b>-&gt;stringFT($fgcolor,$fontname,$ptsize,$angle,$x,$y,$string,\%options)</b></dt> 
<dd>This method uses TrueType to draw a scaled, antialiased string using the TrueType vector font of your choice. It requires that libgd to have been compiled with TrueType support, and for the appropriate TrueType font to be installed on your system. <p>The arguments are as follows:</p>  <pre>  fgcolor    Color index to draw the string in
  fontname   A path to the TrueType (.ttf) font file or a font pattern.
  ptsize     The desired point size (may be fractional)
  angle      The rotation angle, in radians (positive values rotate counter clockwise)
  x,y        X and Y coordinates to start drawing the string
  string     The string itself
    </pre> <p>If successful, the method returns an eight-element list giving the boundaries of the rendered string:</p>  <pre> @bounds[0,1]  Lower left corner (x,y)
 @bounds[2,3]  Lower right corner (x,y)
 @bounds[4,5]  Upper right corner (x,y)
 @bounds[6,7]  Upper left corner (x,y)
    </pre> <p>In case of an error (such as the font not being available, or FT support not being available), the method returns an empty list and sets $@ to the error message.</p> <p>The <b>fontname</b> argument is the name of the font, which can be a full pathname to a <i>.ttf</i> file, or if not the paths in $ENV{GDFONTPATH} will be searched or if empty the libgd compiled DEFAULT_FONTPATH. The TrueType extensions .ttf, .pfa, .pfb or .dfont can be omitted.</p> <p>The string may contain UTF-8 sequences like: &quot;&amp;#192;&quot;</p> <p>You may also call this method from the GD::Image class name, in which case it doesn't do any actual drawing, but returns the bounding box using an inexpensive operation. You can use this to perform layout operations prior to drawing.</p> <p>Using a negative color index will disable antialiasing, as described in the libgd manual page at &lt;https://libgd.github.io/manuals/2.0.35/#gdImageStringFT&gt;.</p> <p>An optional 8th argument allows you to pass a hashref of options to <b>stringFT()</b>. Several hashkeys are recognized: <b>linespacing</b>, <b>charmap</b>, <b>resolution</b>, and <b>kerning</b>.</p> <p>The value of <b>linespacing</b> is supposed to be a multiple of the character height, so setting linespacing to 2.0 will result in double-spaced lines of text. However the current version of libgd (2.0.12) does not do this. Instead the linespacing seems to be double what is provided in this argument. So use a spacing of 0.5 to get separation of exactly one line of text. In practice, a spacing of 0.6 seems to give nice results. Another thing to watch out for is that successive lines of text should be separated by the &quot;\r\n&quot; characters, not just &quot;\n&quot;.</p> <p>The value of <b>charmap</b> is one of &quot;Unicode&quot;, &quot;Shift_JIS&quot; and &quot;Big5&quot;. The interaction between Perl, Unicode and libgd is not clear to me, and you should experiment a bit if you want to use this feature.</p> <p>The value of <b>resolution</b> is the vertical and horizontal resolution, in DPI, in the format &quot;hdpi,vdpi&quot;. If present, the resolution will be passed to the Freetype rendering engine as a hint to improve the appearance of the rendered font.</p> <p>The value of <b>kerning</b> is a flag. Set it to false to turn off the default kerning of text.</p> <p>Example:</p>  <pre> $gd-&gt;stringFT($black,'/c/windows/Fonts/pala.ttf',40,0,20,90,
              &quot;hi there\r\nbye now&quot;,
              {linespacing=&gt;0.6,
               charmap  =&gt; 'Unicode',
              });
    </pre> <p>If GD was compiled with fontconfig support, and the fontconfig library is available on your system, then you can use a font name pattern instead of a path. Patterns are described in fontconfig and will look something like this &quot;Times:italic&quot;. For backward compatibility, this feature is disabled by default. You must enable it by calling <b>useFontConfig</b>(1) prior to the <b>stringFT()</b> call.</p>  <pre>   $image-&gt;useFontConfig(1);
    </pre> <p>For backward compatibility with older versions of the FreeType library, the alias <b>stringTTF()</b> is also recognized.</p> </dd> 
<dt><b>$hasfontconfig</b><b> = </b><b>$image</b><b>-&gt;useFontConfig($flag)</b></dt> 
<dd>Call <b>useFontConfig()</b> with a value of 1 in order to enable support for fontconfig font patterns (see stringFT). Regardless of the value of $flag, this method will return a true value if the fontconfig library is present, or false otherwise. <p>This method can also be called as a class method of GD::Image;</p> </dd> 
<dt><b>$result</b><b> = </b><b>$image</b><b>-&gt;stringFTCircle($cx,$cy,$radius,$textRadius,$fillPortion,$font,$points,$top,$bottom,$fgcolor)</b></dt> 
<dd>This draws text in a circle. Currently (libgd 2.0.33) this function does not work for me, but the interface is provided for completeness. The call signature is somewhat complex. Here is an excerpt from the libgd manual page: <p>Draws the text strings specified by top and bottom on the image, curved along the edge of a circle of radius radius, with its center at cx and cy. top is written clockwise along the top; bottom is written counterclockwise along the bottom. textRadius determines the &quot;height&quot; of each character; if textRadius is 1/2 of radius, characters extend halfway from the edge to the center. fillPortion varies from 0 to 1.0, with useful values from about 0.4 to 0.9, and determines how much of the 180 degrees of arc assigned to each section of text is actually occupied by text; 0.9 looks better than 1.0 which is rather crowded. font is a freetype font; see gdImageStringFT. points is passed to the freetype engine and has an effect on hinting; although the size of the text is determined by radius, textRadius, and fillPortion, you should pass a point size that &quot;hints&quot; appropriately -- if you know the text will be large, pass a large point size such as 24.0 to get the best results. fgcolor can be any color, and may have an alpha component, do blending, etc.</p> <p>Returns a true value on success.</p> </dd>
</dl> <h3>Alpha channels</h3>
<p>The alpha channel methods allow you to control the way drawings are processed according to the alpha channel. When true color is turned on, colors are encoded as four bytes, in which the last three bytes are the RGB color values, and the first byte is the alpha channel. Therefore the hexadecimal representation of a non transparent RGB color will be: C=0x00(rr)(bb)(bb)</p>
<p>When alpha blending is turned on, you can use the first byte of the color to control the transparency, meaning that a rectangle painted with color 0x00(rr)(bb)(bb) will be opaque, and another one painted with 0x7f(rr)(gg)(bb) will be transparent. The Alpha value must be &gt;= 0 and &lt;= 0x7f.</p>
<dl> 
<dt><b>$image</b><b>-&gt;alphaBlending($integer)</b></dt> 
<dd>The <b>alphaBlending()</b> method allows for two different modes of drawing on truecolor images. In blending mode, which is on by default (libgd 2.0.2 and above), the alpha channel component of the color supplied to all drawing functions, such as &quot;setPixel&quot;, determines how much of the underlying color should be allowed to shine through. As a result, GD automatically blends the existing color at that point with the drawing color, and stores the result in the image. The resulting pixel is opaque. In non-blending mode, the drawing color is copied literally with its alpha channel information, replacing the destination pixel. Blending mode is not available when drawing on palette images. <p>Pass a value of 1 for blending mode, and 0 for non-blending mode.</p> </dd> 
<dt><b>$image</b><b>-&gt;saveAlpha($saveAlpha)</b></dt> 
<dd>By default, GD (libgd 2.0.2 and above) does not attempt to save full alpha channel information (as opposed to single-color transparency) when saving PNG images. (PNG is currently the only output format supported by gd which can accommodate alpha channel information.) This saves space in the output file. If you wish to create an image with alpha channel information for use with tools that support it, call saveAlpha(1) to turn on saving of such information, and call alphaBlending(0) to turn off alpha blending within the library so that alpha channel information is actually stored in the image rather than being composited immediately at the time that drawing functions are invoked.</dd>
</dl> <h3>Miscellaneous Image Methods</h3>
<p>These are various utility methods that are useful in some circumstances.</p>
<dl> 
<dt><b>$image</b><b>-&gt;interlaced([$flag])</b></dt> 
<dd>This method sets or queries the image's interlaced setting. Interlace produces a cool venetian blinds effect on certain viewers. Provide a true parameter to set the interlace attribute. Provide undef to disable it. Call the method without parameters to find out the current setting.</dd> 
<dt><b>($width,$height) = </b><b>$image</b><b>-&gt;getBounds()</b></dt> 
<dd>This method will return a two-member list containing the width and height of the image. You query but not change the size of the image once it's created.</dd> 
<dt><b>$width</b><b> = </b><b>$image</b><b>-&gt;width</b></dt> 
 
<dt><b>$height</b><b> = </b><b>$image</b><b>-&gt;height</b></dt> 
<dd>Return the width and height of the image, respectively.</dd> 
<dt><b>$is_truecolor</b><b> = </b><b>$image</b><b>-&gt;isTrueColor()</b></dt> 
<dd>This method will return a Boolean representing whether the image is true color or not.</dd> 
<dt><b>$flag</b><b> = </b><b>$image1</b><b>-&gt;compare($image2)</b></dt> 
<dd>Compare two images and return a bitmap describing the differences found, if any. The return value must be logically AND'ed with one or more constants in order to determine the differences. The following constants are available:  <pre>  GD_CMP_IMAGE             The two images look different
  GD_CMP_NUM_COLORS        The two images have different numbers of colors
  GD_CMP_COLOR             The two images' palettes differ
  GD_CMP_SIZE_X            The two images differ in the horizontal dimension
  GD_CMP_SIZE_Y            The two images differ in the vertical dimension
  GD_CMP_TRANSPARENT       The two images have different transparency
  GD_CMP_BACKGROUND        The two images have different background colors
  GD_CMP_INTERLACE         The two images differ in their interlace
  GD_CMP_TRUECOLOR         The two images are not both true color
    </pre> <p>The most important of these is GD_CMP_IMAGE, which will tell you whether the two images will look different, ignoring differences in the order of colors in the color palette and other invisible changes. The constants are not imported by default, but must be imported individually or by importing the :cmp tag. Example:</p>  <pre>  use GD qw(:DEFAULT :cmp);
  # get $image1 from somewhere
  # get $image2 from somewhere
  if ($image1-&gt;compare($image2) &amp; GD_CMP_IMAGE) {
     warn &quot;images differ!&quot;;
  }
    </pre> </dd> 
<dt><b>$image</b><b>-&gt;clip($x1,$y1,$x2,$y2)</b></dt> 
 
<dt><b>($x1,$y1,$x2,$y2) = </b><b>$image</b><b>-&gt;clip</b></dt> 
<dd>Set or get the clipping rectangle. When the clipping rectangle is set, all drawing will be clipped to occur within this rectangle. The clipping rectangle is initially set to be equal to the boundaries of the whole image. Change it by calling <b>clip()</b> with the coordinates of the new clipping rectangle. Calling <b>clip()</b> without any arguments will return the current clipping rectangle.</dd> 
<dt><b>$flag</b><b> = </b><b>$image</b><b>-&gt;boundsSafe($x,$y)</b></dt> 
<dd>The <b>boundsSafe()</b> method will return true if the point indicated by ($x,$y) is within the clipping rectangle, or false if it is not. If the clipping rectangle has not been set, then it will return true if the point lies within the image boundaries.</dd>
</dl> <h3>Grouping Methods</h3>
<p>GD does not support grouping of objects, but GD::SVG does. In that subclass, the following methods declare new groups of graphical objects:</p>
<dl> 
<dt>$image-&gt;startGroup([$id,\%style])</dt> 
 
<dt>$image-&gt;<b>endGroup()</b></dt> 
 
<dt>$group = $image-&gt;newGroup</dt> 
<dd>See GD::SVG for information.</dd>
</dl> <h2>Polygons</h2>
<p>A few primitive polygon creation and manipulation methods are provided. They aren't part of the Gd library, but I thought they might be handy to have around (they're borrowed from my qd.pl Quickdraw library). Also see GD::Polyline.</p>
<dl> 
<dt><b>$poly</b><b> = GD::Polygon-&gt;new</b></dt> 
<dd>Create an empty polygon with no vertices.  <pre>        $poly = GD::Polygon-&gt;new;
    </pre> </dd> 
<dt><b>$poly</b><b>-&gt;addPt($x,$y)</b></dt> 
<dd>Add point (x,y) to the polygon.  <pre>        $poly-&gt;addPt(0,0);
        $poly-&gt;addPt(0,50);
        $poly-&gt;addPt(25,25);
        $myImage-&gt;fillPoly($poly,$blue);
    </pre> </dd> 
<dt><b>($x,$y) = </b><b>$poly</b><b>-&gt;getPt($index)</b></dt> 
<dd>Retrieve the point at the specified vertex.  <pre>        ($x,$y) = $poly-&gt;getPt(2);
    </pre> </dd> 
<dt><b>$poly</b><b>-&gt;setPt($index,$x,$y)</b></dt> 
<dd>Change the value of an already existing vertex. It is an error to set a vertex that isn't already defined.  <pre>        $poly-&gt;setPt(2,100,100);
    </pre> </dd> 
<dt><b>($x,$y) = </b><b>$poly</b><b>-&gt;deletePt($index)</b></dt> 
<dd>Delete the specified vertex, returning its value.  <pre>        ($x,$y) = $poly-&gt;deletePt(1);
    </pre> </dd> 
<dt><b>$poly</b><b>-&gt;clear()</b></dt> 
<dd>Delete all vertices, restoring the polygon to its initial empty state.</dd> 
<dt><b>$poly</b><b>-&gt;toPt($dx,$dy)</b></dt> 
<dd>Draw from current vertex to a new vertex, using relative (dx,dy) coordinates. If this is the first point, act like <b>addPt()</b>.  <pre>        $poly-&gt;addPt(0,0);
        $poly-&gt;toPt(0,50);
        $poly-&gt;toPt(25,-25);
        $myImage-&gt;fillPoly($poly,$blue);
    </pre> </dd> 
<dt><b>$vertex_count</b><b> = </b><b>$poly</b><b>-&gt;length</b></dt> 
<dd>Return the number of vertices in the polygon.  <pre>        $points = $poly-&gt;length;
    </pre> </dd> 
<dt><b>@vertices</b><b> = </b><b>$poly</b><b>-&gt;vertices</b></dt> 
<dd>Return a list of all the vertices in the polygon object. Each member of the list is a reference to an (x,y) array.  <pre>        @vertices = $poly-&gt;vertices;
        foreach $v (@vertices)
           print join(&quot;,&quot;,@$v),&quot;\n&quot;;
        }
    </pre> </dd> 
<dt><b>@rect</b><b> = </b><b>$poly</b><b>-&gt;bounds</b></dt> 
<dd>Return the smallest rectangle that completely encloses the polygon. The return value is an array containing the (left,top,right,bottom) of the rectangle.  <pre>        ($left,$top,$right,$bottom) = $poly-&gt;bounds;
    </pre> </dd> 
<dt><b>$poly</b><b>-&gt;offset($dx,$dy)</b></dt> 
<dd>Offset all the vertices of the polygon by the specified horizontal (dh) and vertical (dy) amounts. Positive numbers move the polygon down and to the right.  <pre>        $poly-&gt;offset(10,30);
    </pre> </dd> 
<dt><b>$poly</b><b>-&gt;rotate($rad)</b></dt> 
<dd>Rotate all the vertices of the polygon by the specified clockwise radian angle.  <pre>        use Math::Trig;
        $poly-&gt;rotate(deg2rad(180));
    </pre> </dd> 
<dt><b>$poly</b><b>-&gt;map($srcL,$srcT,$srcR,$srcB,$destL,$dstT,$dstR,$dstB)</b></dt> 
<dd>Map the polygon from a source rectangle to an equivalent position in a destination rectangle, moving it and resizing it as necessary. See polys.pl for an example of how this works. Both the source and destination rectangles are given in (left,top,right,bottom) coordinates. For convenience, you can use the polygon's own bounding box as the source rectangle.  <pre>        # Make the polygon really tall
        $poly-&gt;map($poly-&gt;bounds,0,0,50,200);
    </pre> </dd> 
<dt><b>$poly</b><b>-&gt;scale($sx,[$sy, [$tx,$ty]])</b></dt> 
<dd>Scale each vertex of the polygon by the X and Y factors indicated by sx and sy. For example scale(2,2) will make the polygon twice as large. For best results, move the center of the polygon to position (0,0) before you scale, then move it back to its previous position. Accepts an optional offset vector. <p>Undefined $sy defaults to $sx, ie. scale(2.0) scales the polyon by 2.</p> </dd> 
<dt><b>$poly</b><b>-&gt;transform($sx,$sy, </b><b>$rx</b><b>,$ry, </b><b>$tx</b><b>,$ty)</b></dt> 
<dd>Run each vertex of the polygon through a 2D affine transformation matrix, where sx and sy are the X and Y scaling factors, rx and ry are the X and Y rotation factors, and tx and ty are X and Y offsets. See the Adobe PostScript Reference, page 154 for a full explanation, or experiment. <p>libgd:</p>  <pre>    The transformation matrix is created using 6 numbers:
    matrix[0] == xx
    matrix[1] == yx
    matrix[2] == xy
    matrix[3] == xy (probably meaning yy here)
    matrix[4] == x0
    matrix[5] == y0
    where the transformation of a given point (x,y) is given by:
    x_new = xx * x + xy * y + x0;
    y_new = yx * x + yy * y + y0;
    </pre> <p>Thus offset by ($tx,$ty) is &quot;transform(1,1,0,0,$tx,$ty)&quot;, scale by ($sx,$sy) is &quot;transform($sx,$sy,0,0,0,0)&quot;, and rotation by clockwise radians ($r) is</p>  <pre>    ($s,$c) = (sin($r),cos($r));
    $poly-&gt;transform($c,$s,-$s,$c,0,0);
    </pre> </dd>
</dl> <h3>GD::Polyline</h3>
<p>Please see GD::Polyline for information on creating open polygons and splines.</p> <h2>Font Utilities</h2>
<p>The libgd library (used by the Perl GD library) has built-in support for about half a dozen fonts, which were converted from public-domain X Windows fonts. For more fonts, compile libgd with TrueType support and use the <b>stringFT()</b> call.</p>
<p>If you wish to add more built-in fonts, the directory bdf_scripts contains two contributed utilities that may help you convert X-Windows BDF-format fonts into the format that libgd uses internally. However these scripts were written for earlier versions of GD which included its own mini-gd library. These scripts will have to be adapted for use with libgd, and the libgd library itself will have to be recompiled and linked! Please do not contact me for help with these scripts: they are unsupported.</p>
<p>Each of these fonts is available both as an imported global (e.g. <b>gdSmallFont</b>) and as a package method (e.g. <b>GD::Font-&gt;Small</b>).</p>
<dl> 
<dt><b>gdSmallFont</b></dt> 
 
<dt><b>GD::Font-&gt;Small</b></dt> 
<dd>This is the basic small font, &quot;borrowed&quot; from a well known public domain 6x12 font.</dd> 
<dt><b>gdLargeFont</b></dt> 
 
<dt><b>GD::Font-&gt;Large</b></dt> 
<dd>This is the basic large font, &quot;borrowed&quot; from a well known public domain 8x16 font.</dd> 
<dt><b>gdMediumBoldFont</b></dt> 
 
<dt><b>GD::Font-&gt;MediumBold</b></dt> 
<dd>This is a bold font intermediate in size between the small and large fonts, borrowed from a public domain 7x13 font;</dd> 
<dt><b>gdTinyFont</b></dt> 
 
<dt><b>GD::Font-&gt;Tiny</b></dt> 
<dd>This is a tiny, almost unreadable font, 5x8 pixels wide.</dd> 
<dt><b>gdGiantFont</b></dt> 
 
<dt><b>GD::Font-&gt;Giant</b></dt> 
<dd>This is a 9x15 bold font converted by Jan Pazdziora from a sans serif X11 font.</dd> 
<dt><b>$font</b><b>-&gt;nchars</b></dt> 
<dd>This returns the number of characters in the font.  <pre>        print &quot;The large font contains &quot;,gdLargeFont-&gt;nchars,&quot; characters\n&quot;;
    </pre> </dd> 
<dt><b>$font</b><b>-&gt;offset</b></dt> 
<dd>This returns the ASCII value of the first character in the font</dd> 
<dt><b>$width</b><b> = </b><b>$font</b><b>-&gt;width</b></dt> 
 
<dt><b>$height</b><b> = </b><b>$font</b><b>-&gt;height</b></dt> 
 
<dt>&quot;height&quot;</dt> 
<dd>These return the width and height of the font.  <pre>  ($w,$h) = (gdLargeFont-&gt;width,gdLargeFont-&gt;height);
    </pre> </dd>
</dl> <h2>Helper Functions</h2>
<dl> 
<dt>GD::LIBGD_VERSION</dt> 
<dd>Returns a number of the libgd VERSION, like 2.0204, 2.0033 or 2.01.</dd> 
<dt>GD::VERSION_STRING</dt> 
<dd>Returns the string of the libgd VERSION, like &quot;2.2.4&quot;.</dd> 
<dt>GD::constant</dt> 

</dl> <h2>Obtaining the C-language version of gd</h2>
<p>libgd, the C-language version of gd, can be obtained at URL http://libgd.org/ Directions for installing and using it can be found at that site. Please do not contact me for help with libgd.</p> <h2>AUTHOR</h2>
<p>The GD.pm interface is copyright 1995-2010, Lincoln D. Stein. This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. package for details.</p>
<p>The latest versions of GD.pm are available at</p>

<pre>  https://github.com/lstein/Perl-GD
</pre> <h2>SEE ALSO</h2>
<p>GD::Polyline, GD::SVG, GD::Simple, Image::Magick</p>
