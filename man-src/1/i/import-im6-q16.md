---
title: "import-im6-q16(1)"
name: "import-im6-q16"
section: "1"
letter: "i"
url: "/docs/linux/man/1-import-im6-q16/"
description: "import – saves any visible window on an X server and outputs it as an image file. You can capture a single window, the entire screen, or any rectangular portion of the screen."
---

<p>import &#8211; saves any visible window on an X server and outputs it as an image file. You can capture a single window, the entire screen, or any rectangular portion of the screen. </p>
<h2>Synopsis</h2>
<dl>
<dt><code>import-im6.q16</code> [<i>options</i>] <i>output-file</i></dt>
</dl>
<h2>Overview</h2>
<p>The <code>import-im6.q16</code> program is a member of the ImageMagick-ims6.q16(1) suite of tools. Use it to capture some or all of an X server screen and save the image to a file. </p>
<p> For more information about the import command, point your browser to file:///usr/share/doc/imagemagick-6-common/html/www/import.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/import.php.">https://www.imagemagick.org/script/import.php.</a></p>
<h2>Description</h2>
<p>Image Settings:<br/>
&nbsp;&nbsp;-adjoin&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;join images into a single multi-image file<br/>
&nbsp;&nbsp;-border&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;include window border in the output image<br/>
&nbsp;&nbsp;-channel type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply option to select image channels<br/>
&nbsp;&nbsp;-colorspace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alternate image colorspace<br/>
&nbsp;&nbsp;-comment string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;annotate image with comment<br/>
&nbsp;&nbsp;-compress type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of pixel compression when writing the image<br/>
&nbsp;&nbsp;-define format:option<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;define one or more image format options<br/>
&nbsp;&nbsp;-density geometry&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical density of the image<br/>
&nbsp;&nbsp;-depth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image depth<br/>
&nbsp;&nbsp;-descend&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;obtain image by descending window hierarchy<br/>
&nbsp;&nbsp;-display server&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;X server to contact<br/>
&nbsp;&nbsp;-dispose method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;layer disposal method<br/>
&nbsp;&nbsp;-dither method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply error diffusion to image<br/>
&nbsp;&nbsp;-delay centiseconds&nbsp;&nbsp;display the next image after pausing<br/>
&nbsp;&nbsp;-encipher filename&nbsp;&nbsp;&nbsp;convert plain pixels to cipher pixels<br/>
&nbsp;&nbsp;-endian type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;endianness&nbsp;(MSB or LSB)&nbsp;of the image<br/>
&nbsp;&nbsp;-encoding type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;text encoding type<br/>
&nbsp;&nbsp;-filter type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use this filter when resizing an image<br/>
&nbsp;&nbsp;-format&nbsp;&quot;string&quot;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;output formatted image characteristics<br/>
&nbsp;&nbsp;-frame&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;include window manager frame<br/>
&nbsp;&nbsp;-gravity direction&nbsp;&nbsp;&nbsp;which direction to gravitate towards<br/>
&nbsp;&nbsp;-identify&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;identify the format and characteristics of the image<br/>
&nbsp;&nbsp;-interlace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;None, Line, Plane, or Partition<br/>
&nbsp;&nbsp;-interpolate method&nbsp;&nbsp;pixel color interpolation method<br/>
&nbsp;&nbsp;-label string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;assign a label to an image<br/>
&nbsp;&nbsp;-limit type value&nbsp;&nbsp;&nbsp;&nbsp;Area, Disk, Map, or Memory resource limit<br/>
&nbsp;&nbsp;-monitor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;monitor progress<br/>
&nbsp;&nbsp;-page geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size and location of an image canvas<br/>
&nbsp;&nbsp;-pause seconds&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seconds delay between snapshots<br/>
&nbsp;&nbsp;-pointsize value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;font point size<br/>
&nbsp;&nbsp;-quality value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;JPEG/MIFF/PNG compression level<br/>
&nbsp;&nbsp;-quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;suppress all warning messages<br/>
&nbsp;&nbsp;-regard-warnings&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pay attention to warning messages<br/>
&nbsp;&nbsp;-repage geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size and location of an image canvas<br/>
&nbsp;&nbsp;-respect-parentheses settings remain in effect until parenthesis boundary<br/>
&nbsp;&nbsp;-sampling-factor geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical sampling factor<br/>
&nbsp;&nbsp;-scene value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image scene number<br/>
&nbsp;&nbsp;-screen&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;select image from root window<br/>
&nbsp;&nbsp;-seed value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seed a new sequence of pseudo-random numbers<br/>
&nbsp;&nbsp;-set property value&nbsp;&nbsp;set an image property<br/>
&nbsp;&nbsp;-silent&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;operate silently, i.e. don&#8217;t ring any bells&nbsp;<br/>
&nbsp;&nbsp;-snaps value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;number of screen snapshots<br/>
&nbsp;&nbsp;-support factor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;resize support:&nbsp;&gt;&nbsp;1.0 is blurry,&nbsp;&lt;&nbsp;1.0 is sharp<br/>
&nbsp;&nbsp;-synchronize&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;synchronize image to storage device<br/>
&nbsp;&nbsp;-taint&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;declare the image as modified<br/>
&nbsp;&nbsp;-transparent-color color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent color<br/>
&nbsp;&nbsp;-treedepth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;color tree depth<br/>
&nbsp;&nbsp;-verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print detailed information about the image<br/>
&nbsp;&nbsp;-virtual-pixel method<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constant, Edge, Mirror, or Tile<br/>
&nbsp;&nbsp;-window id&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;select window with this id or name </p>
<p> Image Operators:<br/>
&nbsp;&nbsp;-annotate geometry text<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;annotate the image with text<br/>
&nbsp;&nbsp;-colors value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;preferred number of colors in the image<br/>
&nbsp;&nbsp;-crop geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;preferred size and location of the cropped image<br/>
&nbsp;&nbsp;-geometry geometry&nbsp;&nbsp;&nbsp;preferred size or location of the image<br/>
&nbsp;&nbsp;-help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print program options<br/>
&nbsp;&nbsp;-monochrome&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transform image to black and white<br/>
&nbsp;&nbsp;-negate&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;replace each pixel with its complementary color&nbsp;<br/>
&nbsp;&nbsp;-quantize colorspace reduce colors in this colorspace<br/>
&nbsp;&nbsp;-resize geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;resize the image<br/>
&nbsp;&nbsp;-rotate degrees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply Paeth rotation to the image<br/>
&nbsp;&nbsp;-strip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;strip image of all profiles and comments<br/>
&nbsp;&nbsp;-thumbnail geometry&nbsp;&nbsp;create a thumbnail of the image<br/>
&nbsp;&nbsp;-transparent color&nbsp;&nbsp;&nbsp;make this color transparent within the image<br/>
&nbsp;&nbsp;-trim&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;trim image edges<br/>
&nbsp;&nbsp;-type type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image type </p>
<p> Miscellaneous Options:<br/>
&nbsp;&nbsp;-debug events&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display copious debugging information<br/>
&nbsp;&nbsp;-help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print program options<br/>
&nbsp;&nbsp;-log format&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;format of debugging information<br/>
&nbsp;&nbsp;-list type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print a list of supported option arguments<br/>
&nbsp;&nbsp;-version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print version information </p>
<p> By default, &#8216;file&#8217; is written in the Postscript image format. To specify a particular image format, precede the filename with an image format name and a colon (i.e. ps:image) or specify the image type as the filename suffix (i.e. image.ps). Specify &#8216;file&#8217; as &#8216;-&#8216; for standard input or output.</p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/1-imagemagick-im6-q16/">ImageMagick-im6.q16</a>(1) </p>
<h2>Copyright</h2>
<p><code>Copyright (C) 1999-2020 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/imagemagick-6-common/html/www/license.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/license.php">https://www.imagemagick.org/script/license.php</a></code></p>
