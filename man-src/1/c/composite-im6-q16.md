---
title: "composite-im6-q16(1)"
name: "composite-im6-q16"
section: "1"
letter: "c"
url: "/docs/linux/man/1-composite-im6-q16/"
description: "composite – overlaps one image over another."
---

<p>composite &#8211; overlaps one image over another. </p>
<h2>Synopsis</h2>
<dl>
<dt><code>composite-im6.q16</code> <code>[</code> <i>options</i> <code>&#8230; ]</code> <i>change-file base-file</i> <code>[</code> <i>mask-file</i> <code>]</code> <i>output-image</i></dt>
</dl>
<h2>Overview</h2>
<p>The <code>composite-im6.q16</code> program is a member of the ImageMagick-ims6.q16(1) suite of tools. Use it to overlap one image over another. </p>
<p> For more information about the composite command, point your browser to file:///usr/share/doc/imagemagick-6-common/html/www/composite.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="http://imagemagick.org/script/composite.php.">http://imagemagick.org/script/composite.php.</a></p>
<h2>Description</h2>
<p>Image Settings:<br/>
&nbsp;&nbsp;-affine matrix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;affine transform matrix<br/>
&nbsp;&nbsp;-alpha option&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;on, activate, off, deactivate, set, opaque, copy<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent, extract, background, or shape<br/>
&nbsp;&nbsp;-authenticate value&nbsp;&nbsp;decrypt image with this password<br/>
&nbsp;&nbsp;-blue-primary point&nbsp;&nbsp;chromaticity blue primary point<br/>
&nbsp;&nbsp;-channel type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply option to select image channels<br/>
&nbsp;&nbsp;-colorspace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alternate image colorspace<br/>
&nbsp;&nbsp;-comment string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;annotate image with comment<br/>
&nbsp;&nbsp;-compose operator&nbsp;&nbsp;&nbsp;&nbsp;composite operator<br/>
&nbsp;&nbsp;-compress type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of pixel compression when writing the image<br/>
&nbsp;&nbsp;-decipher filename&nbsp;&nbsp;&nbsp;convert cipher pixels to plain pixels<br/>
&nbsp;&nbsp;-define format:option<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;define one or more image format options<br/>
&nbsp;&nbsp;-depth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image depth<br/>
&nbsp;&nbsp;-density geometry&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical density of the image<br/>
&nbsp;&nbsp;-display server&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;get image or font from this X server<br/>
&nbsp;&nbsp;-dispose method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;layer disposal method<br/>
&nbsp;&nbsp;-dither method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply error diffusion to image<br/>
&nbsp;&nbsp;-encipher filename&nbsp;&nbsp;&nbsp;convert plain pixels to cipher pixels<br/>
&nbsp;&nbsp;-encoding type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;text encoding type<br/>
&nbsp;&nbsp;-endian type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;endianness&nbsp;(MSB or LSB)&nbsp;of the image<br/>
&nbsp;&nbsp;-filter type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use this filter when resizing an image<br/>
&nbsp;&nbsp;-font name&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;render text with this font<br/>
&nbsp;&nbsp;-format&nbsp;&quot;string&quot;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;output formatted image characteristics<br/>
&nbsp;&nbsp;-gravity type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;which direction to gravitate towards<br/>
&nbsp;&nbsp;-green-primary point chromaticity green primary point<br/>
&nbsp;&nbsp;-interlace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of image interlacing scheme<br/>
&nbsp;&nbsp;-interpolate method&nbsp;&nbsp;pixel color interpolation method<br/>
&nbsp;&nbsp;-label string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;assign a label to an image<br/>
&nbsp;&nbsp;-limit type value&nbsp;&nbsp;&nbsp;&nbsp;pixel cache resource limit<br/>
&nbsp;&nbsp;-matte&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;store matte channel if the image has one<br/>
&nbsp;&nbsp;-monitor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;monitor progress<br/>
&nbsp;&nbsp;-page geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size and location of an image canvas&nbsp;(setting)<br/>
&nbsp;&nbsp;-pointsize value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;font point size<br/>
&nbsp;&nbsp;-quality value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;JPEG/MIFF/PNG compression level<br/>
&nbsp;&nbsp;-quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;suppress all warning messages<br/>
&nbsp;&nbsp;-red-primary point&nbsp;&nbsp;&nbsp;chromaticity red primary point<br/>
&nbsp;&nbsp;-regard-warnings&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pay attention to warning messages<br/>
&nbsp;&nbsp;-repage geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size and location of an image canvas&nbsp;(operator)<br/>
&nbsp;&nbsp;-respect-parentheses settings remain in effect until parenthesis boundary<br/>
&nbsp;&nbsp;-sampling-factor geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical sampling factor<br/>
&nbsp;&nbsp;-scene value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image scene number<br/>
&nbsp;&nbsp;-seed value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seed a new sequence of pseudo-random numbers<br/>
&nbsp;&nbsp;-size geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;width and height of image<br/>
&nbsp;&nbsp;-support factor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;resize support:&nbsp;&gt;&nbsp;1.0 is blurry,&nbsp;&lt;&nbsp;1.0 is sharp<br/>
&nbsp;&nbsp;-synchronize&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;synchronize image to storage device<br/>
&nbsp;&nbsp;-taint&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;declare the image as modified<br/>
&nbsp;&nbsp;-transparent-color color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent color<br/>
&nbsp;&nbsp;-treedepth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;color tree depth<br/>
&nbsp;&nbsp;-tile&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;repeat composite operation across and down image<br/>
&nbsp;&nbsp;-units type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the units of image resolution<br/>
&nbsp;&nbsp;-verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print detailed information about the image<br/>
&nbsp;&nbsp;-virtual-pixel method<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;virtual pixel access method<br/>
&nbsp;&nbsp;-white-point point&nbsp;&nbsp;&nbsp;chromaticity white point </p>
<p> Image Operators:<br/>
&nbsp;&nbsp;-blend geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;blend images<br/>
&nbsp;&nbsp;-border geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;surround image with a border of color<br/>
&nbsp;&nbsp;-bordercolor color&nbsp;&nbsp;&nbsp;border color<br/>
&nbsp;&nbsp;-colors value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;preferred number of colors in the image<br/>
&nbsp;&nbsp;-displace geometry&nbsp;&nbsp;&nbsp;shift image pixels defined by a displacement map<br/>
&nbsp;&nbsp;-dissolve value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;dissolve the two images a given percent<br/>
&nbsp;&nbsp;-distort geometry&nbsp;&nbsp;&nbsp;&nbsp;shift lookup according to a absolute distortion map<br/>
&nbsp;&nbsp;-extract geometry&nbsp;&nbsp;&nbsp;&nbsp;extract area from image<br/>
&nbsp;&nbsp;-geometry geometry&nbsp;&nbsp;&nbsp;location of the composite image<br/>
&nbsp;&nbsp;-identify&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;identify the format and characteristics of the image<br/>
&nbsp;&nbsp;-monochrome&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transform image to black and white<br/>
&nbsp;&nbsp;-negate&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;replace each pixel with its complementary color&nbsp;<br/>
&nbsp;&nbsp;-profile filename&nbsp;&nbsp;&nbsp;&nbsp;add ICM or IPTC information profile to image<br/>
&nbsp;&nbsp;-quantize colorspace reduce colors in this colorspace<br/>
&nbsp;&nbsp;-rotate degrees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply Paeth rotation to the image<br/>
&nbsp;&nbsp;-resize geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;resize the image<br/>
&nbsp;&nbsp;-sharpen geometry&nbsp;&nbsp;&nbsp;&nbsp;sharpen the image<br/>
&nbsp;&nbsp;-shave geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;shave pixels from the image edges<br/>
&nbsp;&nbsp;-stegano offset&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;hide watermark within an image<br/>
&nbsp;&nbsp;-stereo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;combine two image to create a stereo anaglyph<br/>
&nbsp;&nbsp;-strip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;strip image of all profiles and comments<br/>
&nbsp;&nbsp;-thumbnail geometry&nbsp;&nbsp;create a thumbnail of the image<br/>
&nbsp;&nbsp;-transform&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;affine transform image<br/>
&nbsp;&nbsp;-type type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image type<br/>
&nbsp;&nbsp;-unsharp geometry&nbsp;&nbsp;&nbsp;&nbsp;sharpen the image<br/>
&nbsp;&nbsp;-watermark geometry&nbsp;&nbsp;percent brightness and saturation of a watermark<br/>
&nbsp;&nbsp;-write filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;write images to this file </p>
<p> Image Stack Operators:<br/>
&nbsp;&nbsp;-swap indexes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;swap two images in the image sequence </p>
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
<p><code>Copyright (C) 1999-2020 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/imagemagick-6-common/html/www/license.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="http://imagemagick.org/script/license.php">http://imagemagick.org/script/license.php</a></code></p>
