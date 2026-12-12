---
title: "compare-im6-q16(1)"
name: "compare-im6-q16"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compare-im6-q16/"
description: "compare – mathematically and visually annotate the difference between an image and its reconstruction."
---

<p>compare &#8211; mathematically and visually annotate the difference between an image and its reconstruction. </p>
<h2>Synopsis</h2>
<dl>
<dt><code>compare-im6.q16</code> <i>input-file</i> <i>input-file</i> [<i>options</i>] <i>output-file</i></dt>
</dl>
<h2>Overview</h2>
<p>The <code>compare-im6.q16</code> program is a member of the ImageMagick-ims6.q16(1) suite of tools. Use it to mathematically and visually annotate the difference between an image and its reconstruction. </p>
<p> For more information about the compare command, point your browser to file:///usr/share/doc/imagemagick-6-common/html/www/compare.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="http://imagemagick.org/script/compare.php.">http://imagemagick.org/script/compare.php.</a></p>
<h2>Description</h2>
<p>Image Settings:<br/>
&nbsp;&nbsp;-alpha option&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;on, activate, off, deactivate, set, opaque, copy<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent, extract, background, or shape<br/>
&nbsp;&nbsp;-authenticate value&nbsp;&nbsp;decrypt image with this password<br/>
&nbsp;&nbsp;-background color&nbsp;&nbsp;&nbsp;&nbsp;background color<br/>
&nbsp;&nbsp;-channel type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply option to select image channels<br/>
&nbsp;&nbsp;-colorspace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alternate image colorspace<br/>
&nbsp;&nbsp;-compose operator&nbsp;&nbsp;&nbsp;&nbsp;set image composite operator<br/>
&nbsp;&nbsp;-compress type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of pixel compression when writing the image<br/>
&nbsp;&nbsp;-decipher filename&nbsp;&nbsp;&nbsp;convert cipher pixels to plain pixels<br/>
&nbsp;&nbsp;-define format:option<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;define one or more image format options<br/>
&nbsp;&nbsp;-density geometry&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical density of the image<br/>
&nbsp;&nbsp;-depth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image depth<br/>
&nbsp;&nbsp;-dissimilarity-threshold value<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;maximum distortion for&nbsp;(sub)image match<br/>
&nbsp;&nbsp;-encipher filename&nbsp;&nbsp;&nbsp;convert plain pixels to cipher pixels<br/>
&nbsp;&nbsp;-extract geometry&nbsp;&nbsp;&nbsp;&nbsp;extract area from image<br/>
&nbsp;&nbsp;-format&nbsp;&quot;string&quot;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;output formatted image characteristics<br/>
&nbsp;&nbsp;-fuzz distance&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;colors within this distance are considered equal<br/>
&nbsp;&nbsp;-gravity type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical text placement<br/>
&nbsp;&nbsp;-identify&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;identify the format and characteristics of the image<br/>
&nbsp;&nbsp;-interlace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of image interlacing scheme<br/>
&nbsp;&nbsp;-highlight-color color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;emphasize pixel differences with this color<br/>
&nbsp;&nbsp;-limit type value&nbsp;&nbsp;&nbsp;&nbsp;pixel cache resource limit<br/>
&nbsp;&nbsp;-lowlight-color color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;de-emphasize pixel differences with this color<br/>
&nbsp;&nbsp;-mask filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;associate a mask with the image<br/>
&nbsp;&nbsp;-metric type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;measure differences between images with this metric<br/>
&nbsp;&nbsp;-monitor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;monitor progress<br/>
&nbsp;&nbsp;-passphrase filename get the passphrase from this file<br/>
&nbsp;&nbsp;-profile filename&nbsp;&nbsp;&nbsp;&nbsp;add, delete, or apply an image profile<br/>
&nbsp;&nbsp;-quality value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;JPEG/MIFF/PNG compression level<br/>
&nbsp;&nbsp;-quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;suppress all warning messages<br/>
&nbsp;&nbsp;-quantize colorspace reduce colors in this colorspace<br/>
&nbsp;&nbsp;-regard-warnings&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pay attention to warning messages<br/>
&nbsp;&nbsp;-repage geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size and location of an image canvas<br/>
&nbsp;&nbsp;-respect-parentheses settings remain in effect until parenthesis boundary<br/>
&nbsp;&nbsp;-sampling-factor geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical sampling factor<br/>
&nbsp;&nbsp;-seed value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seed a new sequence of pseudo-random numbers<br/>
&nbsp;&nbsp;-set attribute value set an image attribute<br/>
&nbsp;&nbsp;-similarity-threshold value<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;minimum distortion for&nbsp;(sub)image match<br/>
&nbsp;&nbsp;-size geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;width and height of image<br/>
&nbsp;&nbsp;-subimage-search&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;search for subimage<br/>
&nbsp;&nbsp;-synchronize&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;synchronize image to storage device<br/>
&nbsp;&nbsp;-taint&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;declare the image as modified<br/>
&nbsp;&nbsp;-transparent-color color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent color<br/>
&nbsp;&nbsp;-type type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image type<br/>
&nbsp;&nbsp;-verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print detailed information about the image<br/>
&nbsp;&nbsp;-virtual-pixel method<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;virtual pixel access method </p>
<p> Image Operators:<br/>
&nbsp;&nbsp;-brightness-contrast geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;improve brightness&nbsp;/&nbsp;contrast of the image<br/>
&nbsp;&nbsp;-distort method args<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;distort images according to given method and args<br/>
&nbsp;&nbsp;-level value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;adjust the level of image contrast<br/>
&nbsp;&nbsp;-resize geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;resize the image<br/>
&nbsp;&nbsp;-rotate degrees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply Paeth rotation to the image<br/>
&nbsp;&nbsp;-separate&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;separate an image channel into a grayscale image<br/>
&nbsp;&nbsp;-trim&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;trim image edges<br/>
&nbsp;&nbsp;-write filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;write images to this file </p>
<p> Image Sequence Operators:<br/>
&nbsp;&nbsp;-crop geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cut out a rectangular region of the image </p>
<p> Image Stack Operators:<br/>
&nbsp;&nbsp;-delete indexes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;delete the image from the image sequence </p>
<p> Miscellaneous Options:<br/>
&nbsp;&nbsp;-debug events&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display copious debugging information<br/>
&nbsp;&nbsp;-help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print program options<br/>
&nbsp;&nbsp;-log format&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;format of debugging information<br/>
&nbsp;&nbsp;-list type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print a list of supported option arguments<br/>
&nbsp;&nbsp;-version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print version information </p>
<p> By default, the image format of `file&#8217; is determined by its magic number. To specify a particular image format, precede the filename with an image format name and a colon (i.e. ps:image) or specify the image type as the filename suffix (i.e. image.ps). Specify &#8216;file&#8217; as &#8216;-&#8216; for standard input or output. </p>
<p> Two images are considered similar if their difference according to the specified metric and fuzz value is 0, with the exception of the normalized cross correlation metric (NCC), where two images are considered similar when their normalized cross correlation is 1. The default metric is NCC. </p>
<p> The compare program returns 2 on error, 0 if the images are similar, or a value between 0 and 1 if they are not similar.</p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/1-imagemagick-im6-q16/">ImageMagick-im6.q16</a>(1) </p>
<h2>Copyright</h2>
<p><code>Copyright (C) 1999-2020 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/imagemagick-6-common/html/www/license.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="http://imagemagick.org/script/license.php">http://imagemagick.org/script/license.php</a></code></p>
