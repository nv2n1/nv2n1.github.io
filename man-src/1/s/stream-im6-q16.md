---
title: "stream-im6-q16(1)"
name: "stream-im6-q16"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stream-im6-q16/"
description: "stream – a lightweight tool to stream one or more pixel components of the image or portion of the image to your choice of storage formats."
---

<p>stream &#8211; a lightweight tool to stream one or more pixel components of the image or portion of the image to your choice of storage formats. </p>
<h2>Synopsis</h2>
<dl COMPACT>
<dt><code>stream-im6.q16</code> [<i>options</i>] <i>input-file</i> <i>output-file</i></dt>
</dl>
<h2>Overview</h2>
<p><code>Stream</code> is a lightweight tool to stream one or more pixel components of the image or portion of the image to your choice of storage formats. It writes the pixel components as they are read from the input image a row at a time making <code>stream-im6.q16</code> desirable when working with large images or when you require raw pixel components. </p>
<p> For more information about the stream command, point your browser to file:///usr/share/doc/imagemagick-6-common/html/www/stream.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/stream.php.">https://www.imagemagick.org/script/stream.php.</a></p>
<h2>Description</h2>
<p>Image Settings:<br/>
&nbsp;&nbsp;-authenticate value&nbsp;&nbsp;decrypt image with this password<br/>
&nbsp;&nbsp;-channel type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply option to select image channels<br/>
&nbsp;&nbsp;-colorspace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alternate image colorspace<br/>
&nbsp;&nbsp;-compress type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of pixel compression when writing the image<br/>
&nbsp;&nbsp;-define format:option<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;define one or more image format options<br/>
&nbsp;&nbsp;-density geometry&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical density of the image<br/>
&nbsp;&nbsp;-depth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image depth<br/>
&nbsp;&nbsp;-extract geometry&nbsp;&nbsp;&nbsp;&nbsp;extract area from image<br/>
&nbsp;&nbsp;-identify&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;identify the format and characteristics of the image<br/>
&nbsp;&nbsp;-interlace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of image interlacing scheme<br/>
&nbsp;&nbsp;-interpolate method&nbsp;&nbsp;pixel color interpolation method<br/>
&nbsp;&nbsp;-limit type value&nbsp;&nbsp;&nbsp;&nbsp;pixel cache resource limit<br/>
&nbsp;&nbsp;-map components&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;one or more pixel components<br/>
&nbsp;&nbsp;-monitor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;monitor progress<br/>
&nbsp;&nbsp;-quantize colorspace reduce colors in this colorspace<br/>
&nbsp;&nbsp;-quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;suppress all warning messages<br/>
&nbsp;&nbsp;-regard-warnings&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pay attention to warning messages<br/>
&nbsp;&nbsp;-respect-parentheses settings remain in effect until parenthesis boundary<br/>
&nbsp;&nbsp;-sampling-factor geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical sampling factor<br/>
&nbsp;&nbsp;-seed value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seed a new sequence of pseudo-random numbers<br/>
&nbsp;&nbsp;-set attribute value set an image attribute<br/>
&nbsp;&nbsp;-size geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;width and height of image<br/>
&nbsp;&nbsp;-storage-type type&nbsp;&nbsp;&nbsp;pixel storage type<br/>
&nbsp;&nbsp;-synchronize&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;synchronize image to storage device<br/>
&nbsp;&nbsp;-taint&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;declare the image as modified<br/>
&nbsp;&nbsp;-transparent-color color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent color<br/>
&nbsp;&nbsp;-verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print detailed information about the image<br/>
&nbsp;&nbsp;-virtual-pixel method<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;virtual pixel access method </p>
<p> Miscellaneous Options:<br/>
&nbsp;&nbsp;-debug events&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display copious debugging information<br/>
&nbsp;&nbsp;-help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print program options<br/>
&nbsp;&nbsp;-log format&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;format of debugging information<br/>
&nbsp;&nbsp;-list type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print a list of supported option arguments<br/>
&nbsp;&nbsp;-version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print version information </p>
<p> By default, the image format of `file&#8217; is determined by its magic number. To specify a particular image format, precede the filename with an image format name and a colon (i.e. ps:image) or specify the image type as the filename suffix (i.e. image.ps). Specify &#8216;file&#8217; as &#8216;-&#8216; for standard input or output.</p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/1-imagemagick-im6-q16/">ImageMagick-im6.q16</a>(1) </p>
<h2>Copyright</h2>
<p><code>Copyright (C) 1999-2020 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/imagemagick-6-common/html/www/license.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/license.php">https://www.imagemagick.org/script/license.php</a></code></p>
