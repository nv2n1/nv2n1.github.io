---
title: "stream-im7.q16(1)"
name: "stream-im7-q16"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stream-im7-q16/"
description: "stream – a lightweight tool to stream one or more pixel components of the image or portion of the image to your choice of storage formats."
---

<p>stream – a lightweight tool to stream one or more pixel components of the image or portion of the image to your choice of storage formats.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>magick-im7.q16 stream</b> [<i>options</i>] <i>input-file</i> <i>output-file</i></dt> 

</dl><h2>OVERVIEW</h2>
<p><b>Stream</b> is a lightweight tool to stream one or more pixel components of the image or portion of the image to your choice of storage formats. It writes the pixel components as they are read from the input image a row at a time making <b>stream-im7.q16</b> desirable when working with large images or when you require raw pixel components.</p>
<p>For more information about the stream command, point your browser to file:///usr/share/doc/imagemagick-7-common/html/www/stream.html (on debian system you may install the imagemagick-7 package) or https://www.imagemagick.org/script/stream.php.</p> <h2>DESCRIPTION</h2>
<p>Image Settings: <br/> -authenticate value decrypt image with this password <br/> -colorspace type alternate image colorspace <br/> -compress type type of pixel compression when writing the image <br/> -define format:option <br/> define one or more image format options <br/> -density geometry horizontal and vertical density of the image <br/> -depth value image depth <br/> -extract geometry extract area from image <br/> -identify identify the format and characteristics of the image <br/> -interlace type type of image interlacing scheme <br/> -interpolate method pixel color interpolation method <br/> -limit type value pixel cache resource limit <br/> -map components one or more pixel components <br/> -monitor monitor progress <br/> -quantize colorspace reduce colors in this colorspace <br/> -quiet suppress all warning messages <br/> -regard-warnings pay attention to warning messages <br/> -respect-parentheses settings remain in effect until parenthesis boundary <br/> -sampling-factor geometry <br/> horizontal and vertical sampling factor <br/> -seed value seed a new sequence of pseudo-random numbers <br/> -set attribute value set an image attribute <br/> -size geometry width and height of image <br/> -storage-type type pixel storage type <br/> -synchronize synchronize image to storage device <br/> -taint declare the image as modified <br/> -transparent-color color <br/> transparent color <br/> -verbose print detailed information about the image <br/> -virtual-pixel method <br/> virtual pixel access method</p>
<p>Miscellaneous Options: <br/> -channel mask set the image channel mask <br/> -debug events display copious debugging information <br/> -help print program options <br/> -log format format of debugging information <br/> -list type print a list of supported option arguments <br/> -version print version information</p>
<p>By default, the image format of `file' is determined by its magic number. To specify a particular image format, precede the filename with an image format name and a colon (i.e. ps:image) or specify the image type as the filename suffix (i.e. image.ps). Specify 'file' as '-' for standard input or output.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-imagemagick-im7-q16/">ImageMagick-im7.q16</a>(1)</p>
 <h2>COPYRIGHT</h2>
<p><b>Copyright (C) 1999 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/imagemagick-7-common/html/www/license.html (on debian system you may install the imagemagick-7 package) or https://www.imagemagick.org/script/license.php</b></p>
