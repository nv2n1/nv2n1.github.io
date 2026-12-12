---
title: "montage-im6-q16(1)"
name: "montage-im6-q16"
section: "1"
letter: "m"
url: "/docs/linux/man/1-montage-im6-q16/"
description: "montage – create a composite image by combining several separate images. The images are tiled on the composite image optionally adorned with a border, frame, image name, and more."
---

<p>montage &#8211; create a composite image by combining several separate images. The images are tiled on the composite image optionally adorned with a border, frame, image name, and more. </p>
<h2>Synopsis</h2>
<dl COMPACT>
<dt><code>montage-im6.q16</code> <i>input-file[s]</i> [<i>options</i>] <i>output-file</i></dt>
</dl>
<h2>Overview</h2>
<p>The <code>montage-im6.q16</code> program is a member of the ImageMagick-ims6.q16(1) suite of tools. Use it to create a composite image by combining several separate images. The images are tiled on the composite image optionally adorned with a border, frame, image name, and more. </p>
<p> For more information about the montage command, point your browser to file:///usr/share/doc/imagemagick-6-common/html/www/montage.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/montage.php.">https://www.imagemagick.org/script/montage.php.</a></p>
<h2>Description</h2>
<p>Image Settings:<br/>
&nbsp;&nbsp;-adjoin&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;join images into a single multi-image file<br/>
&nbsp;&nbsp;-affine matrix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;affine transform matrix<br/>
&nbsp;&nbsp;-alpha option&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;on, activate, off, deactivate, set, opaque, copy<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent, extract, background, or shape<br/>
&nbsp;&nbsp;-authenticate value&nbsp;&nbsp;decrypt image with this password<br/>
&nbsp;&nbsp;-blue-primary point&nbsp;&nbsp;chromaticity blue primary point<br/>
&nbsp;&nbsp;-bordercolor color&nbsp;&nbsp;&nbsp;border color<br/>
&nbsp;&nbsp;-caption string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;assign a caption to an image<br/>
&nbsp;&nbsp;-channel type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply option to select image channels<br/>
&nbsp;&nbsp;-colors value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;preferred number of colors in the image<br/>
&nbsp;&nbsp;-colorspace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alternate image colorsapce<br/>
&nbsp;&nbsp;-comment string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;annotate image with comment<br/>
&nbsp;&nbsp;-compose operator&nbsp;&nbsp;&nbsp;&nbsp;composite operator<br/>
&nbsp;&nbsp;-compress type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of pixel compression when writing the image<br/>
&nbsp;&nbsp;-define format:option<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;define one or more image format options<br/>
&nbsp;&nbsp;-delay centiseconds&nbsp;&nbsp;display the next image after pausing<br/>
&nbsp;&nbsp;-density geometry&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical density of the image<br/>
&nbsp;&nbsp;-depth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image depth<br/>
&nbsp;&nbsp;-display server&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;query font from this X server<br/>
&nbsp;&nbsp;-dispose method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;layer disposal method<br/>
&nbsp;&nbsp;-dither method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply error diffusion to image<br/>
&nbsp;&nbsp;-draw string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;annotate the image with a graphic primitive<br/>
&nbsp;&nbsp;-encoding type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;text encoding type<br/>
&nbsp;&nbsp;-endian type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;endianness&nbsp;(MSB or LSB)&nbsp;of the image<br/>
&nbsp;&nbsp;-extract geometry&nbsp;&nbsp;&nbsp;&nbsp;extract area from image<br/>
&nbsp;&nbsp;-fill color&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;color to use when filling a graphic primitive<br/>
&nbsp;&nbsp;-filter type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use this filter when resizing an image<br/>
&nbsp;&nbsp;-font name&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;render text with this font<br/>
&nbsp;&nbsp;-format&nbsp;&quot;string&quot;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;output formatted image characteristics<br/>
&nbsp;&nbsp;-gamma value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;level of gamma correction<br/>
&nbsp;&nbsp;-geometry geometry&nbsp;&nbsp;&nbsp;preferred tile and border sizes<br/>
&nbsp;&nbsp;-gravity direction&nbsp;&nbsp;&nbsp;which direction to gravitate towards<br/>
&nbsp;&nbsp;-green-primary point chromaticity green primary point<br/>
&nbsp;&nbsp;-identify&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;identify the format and characteristics of the image<br/>
&nbsp;&nbsp;-interlace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of image interlacing scheme<br/>
&nbsp;&nbsp;-interpolate method&nbsp;&nbsp;pixel color interpolation method<br/>
&nbsp;&nbsp;-kerning value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set the space between two letters<br/>
&nbsp;&nbsp;-label string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;assign a label to an image<br/>
&nbsp;&nbsp;-limit type value&nbsp;&nbsp;&nbsp;&nbsp;pixel cache resource limit<br/>
&nbsp;&nbsp;-matte&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;store matte channel if the image has one<br/>
&nbsp;&nbsp;-mattecolor color&nbsp;&nbsp;&nbsp;&nbsp;frame color<br/>
&nbsp;&nbsp;-mode type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;framing style<br/>
&nbsp;&nbsp;-monitor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;monitor progress<br/>
&nbsp;&nbsp;-origin geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image origin<br/>
&nbsp;&nbsp;-page geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size and location of an image canvas&nbsp;(setting)<br/>
&nbsp;&nbsp;-pointsize value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;font point size<br/>
&nbsp;&nbsp;-profile filename&nbsp;&nbsp;&nbsp;&nbsp;add, delete, or apply an image profile<br/>
&nbsp;&nbsp;-quality value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;JPEG/MIFF/PNG compression level<br/>
&nbsp;&nbsp;-quantize colorspace reduce colors in this colorspace<br/>
&nbsp;&nbsp;-quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;suppress all warning messages<br/>
&nbsp;&nbsp;-red-primary point&nbsp;&nbsp;&nbsp;chromaticity red primary point<br/>
&nbsp;&nbsp;-regard-warnings&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pay attention to warning messages<br/>
&nbsp;&nbsp;-repage geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size and location of an image canvas&nbsp;(operator)<br/>
&nbsp;&nbsp;-respect-parentheses settings remain in effect until parenthesis boundary<br/>
&nbsp;&nbsp;-sampling-factor geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical sampling factor<br/>
&nbsp;&nbsp;-scenes range&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image scene range<br/>
&nbsp;&nbsp;-seed value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seed a new sequence of pseudo-random numbers<br/>
&nbsp;&nbsp;-set attribute value set an image attribute<br/>
&nbsp;&nbsp;-shadow&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;add a shadow beneath a tile to simulate depth<br/>
&nbsp;&nbsp;-size geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;width and height of image<br/>
&nbsp;&nbsp;-stroke color&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;color to use when stroking a graphic primitive<br/>
&nbsp;&nbsp;-support factor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;resize support:&nbsp;&gt;&nbsp;1.0 is blurry,&nbsp;&lt;&nbsp;1.0 is sharp<br/>
&nbsp;&nbsp;-synchronize&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;synchronize image to storage device<br/>
&nbsp;&nbsp;-taint&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;declare the image as modified<br/>
&nbsp;&nbsp;-texture filename&nbsp;&nbsp;&nbsp;&nbsp;name of texture to tile onto the image background<br/>
&nbsp;&nbsp;-thumbnail geometry&nbsp;&nbsp;create a thumbnail of the image<br/>
&nbsp;&nbsp;-tile geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;number of tiles per row and column<br/>
&nbsp;&nbsp;-title string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;decorate the montage image with a title<br/>
&nbsp;&nbsp;-transparent-color color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent color<br/>
&nbsp;&nbsp;-treedepth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;color tree depth<br/>
&nbsp;&nbsp;-trim&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;trim image edges<br/>
&nbsp;&nbsp;-units type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the units of image resolution<br/>
&nbsp;&nbsp;-verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print detailed information about the image<br/>
&nbsp;&nbsp;-virtual-pixel method<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;virtual pixel access method<br/>
&nbsp;&nbsp;-white-point point&nbsp;&nbsp;&nbsp;chromaticity white point </p>
<p> Image Operators:<br/>
&nbsp;&nbsp;-adaptive-sharpen geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;adaptively sharpen pixels;&nbsp;increase effect near edges<br/>
&nbsp;&nbsp;-annotate geometry text<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;annotate the image with text<br/>
&nbsp;&nbsp;-auto-orient&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;automagically orient image<br/>
&nbsp;&nbsp;-blur geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reduce image noise and reduce detail levels<br/>
&nbsp;&nbsp;-border geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;surround image with a border of color<br/>
&nbsp;&nbsp;-crop geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;preferred size and location of the cropped image<br/>
&nbsp;&nbsp;-extent geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set the image size<br/>
&nbsp;&nbsp;-flatten&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flatten a sequence of images<br/>
&nbsp;&nbsp;-flip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flip image in the vertical direction<br/>
&nbsp;&nbsp;-flop&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flop image in the horizontal direction<br/>
&nbsp;&nbsp;-frame geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;surround image with an ornamental border<br/>
&nbsp;&nbsp;-layers method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;optimize or compare image layers<br/>
&nbsp;&nbsp;-monochrome&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transform image to black and white<br/>
&nbsp;&nbsp;-polaroid angle&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;simulate a Polaroid picture<br/>
&nbsp;&nbsp;-resize geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;resize the image<br/>
&nbsp;&nbsp;-rotate degrees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply Paeth rotation to the image<br/>
&nbsp;&nbsp;-scale geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;scale the image<br/>
&nbsp;&nbsp;-strip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;strip image of all profiles and comments<br/>
&nbsp;&nbsp;-transform&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;affine transform image<br/>
&nbsp;&nbsp;-transpose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flip image vertically and rotate 90 degrees<br/>
&nbsp;&nbsp;-transparent color&nbsp;&nbsp;&nbsp;make this color transparent within the image<br/>
&nbsp;&nbsp;-type type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image type<br/>
&nbsp;&nbsp;-unsharp geometry&nbsp;&nbsp;&nbsp;&nbsp;sharpen the image </p>
<p> Image Sequence Operators:<br/>
&nbsp;&nbsp;-coalesce&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;merge a sequence of images<br/>
&nbsp;&nbsp;-composite&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;composite image </p>
<p> Image Stack Operators:<br/>
&nbsp;&nbsp;-clone indexes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;clone an image<br/>
&nbsp;&nbsp;-delete indexes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;delete the image from the image sequence<br/>
&nbsp;&nbsp;-duplicate count,indexes<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;duplicate an image one or more times<br/>
&nbsp;&nbsp;-insert index&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;insert last image into the image sequence<br/>
&nbsp;&nbsp;-reverse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reverse image sequence<br/>
&nbsp;&nbsp;-swap indexes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;swap two images in the image sequence </p>
<p> Miscellaneous Options:<br/>
&nbsp;&nbsp;-debug events&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display copious debugging information<br/>
&nbsp;&nbsp;-help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print program options<br/>
&nbsp;&nbsp;-log format&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;format of debugging information<br/>
&nbsp;&nbsp;-list type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print a list of supported option arguments<br/>
&nbsp;&nbsp;-version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print version information </p>
<p> In addition to those listed above, you can specify these standard X resources as command line options: -background, -bordercolor, -borderwidth, -font, -mattecolor, or -title. </p>
<p> By default, the image format of `file&#8217; is determined by its magic number. To specify a particular image format, precede the filename with an image format name and a colon (i.e. ps:image) or specify the image type as the filename suffix (i.e. image.ps). Specify &#8216;file&#8217; as &#8216;-&#8216; for standard input or output.</p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/1-imagemagick-im6-q16/">ImageMagick-im6.q16</a>(1) </p>
<h2>Copyright</h2>
<p><code>Copyright (C) 1999-2020 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/imagemagick-6-common/html/www/license.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/license.php">https://www.imagemagick.org/script/license.php</a></code></p>
