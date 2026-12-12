---
title: "identify-im6-q16(1)"
name: "identify-im6-q16"
section: "1"
letter: "i"
url: "/docs/linux/man/1-identify-im6-q16/"
description: "identify – describes the format and characteristics of one or more image files."
---

<p>identify &#8211; describes the format and characteristics of one or more image files. </p>
<h2>Synopsis</h2>
<dl>
<dt><code>identify-im6.q16</code> [<i>options</i>] <i>input-file</i></dt>
</dl>
<h2>Overview</h2>
<p>The <code>identify-im6.q16</code> program is a member of the ImageMagick-ims6.q16(1) suite of tools. It describes the format and characteristics of one or more image files. It also reports if an image is incomplete or corrupt. The information returned includes the image number, the file name, the width and height of the image, whether the image is colormapped or not, the number of colors in the image (by default off use <i>-define unique=true</i> option), the number of bytes in the image, the format of the image (JPEG, PNM, etc.), and finally the number of seconds it took to read and process the image. Many more attributes are available with the verbose option. </p>
<p> For more information about the identify command, point your browser to file:///usr/share/doc/imagemagick-6-common/html/www/identify.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/identify.php.">https://www.imagemagick.org/script/identify.php.</a></p>
<h2>Description</h2>
<p>Image Settings:<br/>
&nbsp;&nbsp;-alpha option&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;on, activate, off, deactivate, set, opaque, copy<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent, extract, background, or shape<br/>
&nbsp;&nbsp;-antialias&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;remove pixel-aliasing<br/>
&nbsp;&nbsp;-authenticate value&nbsp;&nbsp;decrypt image with this password<br/>
&nbsp;&nbsp;-channel type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply option to select image channels<br/>
&nbsp;&nbsp;-clip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;clip along the first path from the 8BIM profile<br/>
&nbsp;&nbsp;-clip-mask filename&nbsp;&nbsp;associate a clip mask with the image<br/>
&nbsp;&nbsp;-clip-path id&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;clip along a named path from the 8BIM profile<br/>
&nbsp;&nbsp;-colorspace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alternate image colorspace<br/>
&nbsp;&nbsp;-crop geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cut out a rectangular region of the image<br/>
&nbsp;&nbsp;-define format:option<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;define one or more image format options<br/>
&nbsp;&nbsp;-define unique=true&nbsp;&nbsp;return the number of unique colors in the image<br/>
&nbsp;&nbsp;-density geometry&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical density of the image<br/>
&nbsp;&nbsp;-depth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image depth<br/>
&nbsp;&nbsp;-endian type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;endianness&nbsp;(MSB or LSB)&nbsp;of the image<br/>
&nbsp;&nbsp;-extract geometry&nbsp;&nbsp;&nbsp;&nbsp;extract area from image<br/>
&nbsp;&nbsp;-features distance&nbsp;&nbsp;&nbsp;analyze image features&nbsp;(e.g. contrast, correlation)<br/>
&nbsp;&nbsp;-format&nbsp;&quot;string&quot;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;output formatted image characteristics<br/>
&nbsp;&nbsp;-fuzz distance&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;colors within this distance are considered equal<br/>
&nbsp;&nbsp;-gamma value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;of gamma correction<br/>
&nbsp;&nbsp;-interlace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of image interlacing scheme<br/>
&nbsp;&nbsp;-interpolate method&nbsp;&nbsp;pixel color interpolation method<br/>
&nbsp;&nbsp;-limit type value&nbsp;&nbsp;&nbsp;&nbsp;pixel cache resource limit<br/>
&nbsp;&nbsp;-list type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Color, Configure, Delegate, Format, Magic, Module,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Resource, or Type<br/>
&nbsp;&nbsp;-mask filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;associate a mask with the image<br/>
&nbsp;&nbsp;-matte&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;store matte channel if the image has one<br/>
&nbsp;&nbsp;-moments&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;report image moments<br/>
&nbsp;&nbsp;-monitor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;monitor progress<br/>
&nbsp;&nbsp;-ping&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;efficiently determine image attributes<br/>
&nbsp;&nbsp;-precision value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;maximum number of significant digits to print<br/>
&nbsp;&nbsp;-quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;suppress all warning messages<br/>
&nbsp;&nbsp;-regard-warnings&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pay attention to warning messages<br/>
&nbsp;&nbsp;-respect-parentheses settings remain in effect until parenthesis boundary<br/>
&nbsp;&nbsp;-sampling-factor geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical sampling factor<br/>
&nbsp;&nbsp;-seed value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seed a new sequence of pseudo-random numbers<br/>
&nbsp;&nbsp;-set attribute value set an image attribute<br/>
&nbsp;&nbsp;-size geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;width and height of image<br/>
&nbsp;&nbsp;-strip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;strip image of all profiles and comments<br/>
&nbsp;&nbsp;-unique&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display the number of unique colors in the image<br/>
&nbsp;&nbsp;-units type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the units of image resolution<br/>
&nbsp;&nbsp;-verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print detailed information about the image<br/>
&nbsp;&nbsp;-virtual-pixel method<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;virtual pixel access method </p>
<p> Image Operators:<br/>
&nbsp;&nbsp;-grayscale method&nbsp;&nbsp;&nbsp;&nbsp;convert image to grayscale<br/>
&nbsp;&nbsp;-negate&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;replace each pixel with its complementary color&nbsp; </p>
<p> Miscellaneous Options:<br/>
&nbsp;&nbsp;-debug events&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display copious debugging information<br/>
&nbsp;&nbsp;-help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print program options<br/>
&nbsp;&nbsp;-list type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print a list of supported option arguments<br/>
&nbsp;&nbsp;-log format&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;format of debugging information<br/>
&nbsp;&nbsp;-version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print version information </p>
<p> By default, the image format of `file&#8217; is determined by its magic number. To specify a particular image format, precede the filename with an image format name and a colon (i.e. ps:image) or specify the image type as the filename suffix (i.e. image.ps). Specify &#8216;file&#8217; as &#8216;-&#8216; for standard input or output.</p>
<h2>Note</h2>
<p>Although some options appear to modify the file to be identified, the identify command is strictly <code>read only</code>. For instance, the crop option crops the in-memory image and then describes the result. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/1-imagemagick-im6-q16/">ImageMagick-im6.q16</a>(1) </p>
<h2>Copyright</h2>
<p><code>Copyright (C) 1999-2020 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/imagemagick-6-common/html/www/license.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/license.php">https://www.imagemagick.org/script/license.php</a></code></p>
