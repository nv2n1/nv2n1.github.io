---
title: "mogrify-im6-q16(1)"
name: "mogrify-im6-q16"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mogrify-im6-q16/"
description: "mogrify – resize an image, blur, crop, despeckle, dither, draw on, flip, join, re-sample, and much more. Mogrify overwrites the original image file, whereas,"
---

<p>mogrify &#8211; resize an image, blur, crop, despeckle, dither, draw on, flip, join, re-sample, and much more. Mogrify overwrites the original image file, whereas, </p>
<p> <a href="/docs/linux/man/1-convert-im6-q16/">convert-im6.q16</a>(1) writes to a different image file.</p>
<h2>Synopsis</h2>
<dl COMPACT>
<dt><code>mogrify-im6.q16</code> [<i>options</i>] <i>input-file</i></dt>
</dl>
<h2>Overview</h2>
<p>The <code>mogrify-im6.q16</code> program is a member of the ImageMagick-ims6.q16(1) suite of tools. Use it to resize an image, blur, crop, despeckle, dither, draw on, flip, join, re-sample, and much more. This tool is similar to <a href="/docs/linux/man/1-convert-im6-q16/">convert-im6.q16</a>(1) except the original image file is overwritten with any changes you request. </p>
<p> For more information about the mogrify command, point your browser to file:///usr/share/doc/imagemagick-6-common/html/www/mogrify.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/mogrify.php.">https://www.imagemagick.org/script/mogrify.php.</a></p>
<h2>Description</h2>
<p>Image Settings:<br/>
&nbsp;&nbsp;-adjoin&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;join images into a single multi-image file<br/>
&nbsp;&nbsp;-affine matrix&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;affine transform matrix<br/>
&nbsp;&nbsp;-alpha option&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;activate, deactivate, reset, or set the alpha channel<br/>
&nbsp;&nbsp;-antialias&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;remove pixel-aliasing<br/>
&nbsp;&nbsp;-authenticate value&nbsp;&nbsp;decrypt image with this password<br/>
&nbsp;&nbsp;-attenuate value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;lessen&nbsp;(or intensify)&nbsp;when adding noise to an image<br/>
&nbsp;&nbsp;-background color&nbsp;&nbsp;&nbsp;&nbsp;background color<br/>
&nbsp;&nbsp;-bias value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;add bias when convolving an image<br/>
&nbsp;&nbsp;-black-point-compensation<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use black point compensation<br/>
&nbsp;&nbsp;-blue-primary point&nbsp;&nbsp;chromaticity blue primary point<br/>
&nbsp;&nbsp;-bordercolor color&nbsp;&nbsp;&nbsp;border color<br/>
&nbsp;&nbsp;-caption string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;assign a caption to an image<br/>
&nbsp;&nbsp;-cdl filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;color correct with a color decision list<br/>
&nbsp;&nbsp;-channel type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply option to select image channels<br/>
&nbsp;&nbsp;-colors value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;preferred number of colors in the image<br/>
&nbsp;&nbsp;-colorspace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alternate image colorspace<br/>
&nbsp;&nbsp;-comment string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;annotate image with comment<br/>
&nbsp;&nbsp;-compose operator&nbsp;&nbsp;&nbsp;&nbsp;set image composite operator<br/>
&nbsp;&nbsp;-compress type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of pixel compression when writing the image<br/>
&nbsp;&nbsp;-decipher filename&nbsp;&nbsp;&nbsp;convert cipher pixels to plain pixels<br/>
&nbsp;&nbsp;-define format:option<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;define one or more image format options<br/>
&nbsp;&nbsp;-delay centiseconds&nbsp;&nbsp;display the next image after pausing<br/>
&nbsp;&nbsp;-density geometry&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical density of the image<br/>
&nbsp;&nbsp;-depth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image depth<br/>
&nbsp;&nbsp;-direction type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;render text right-to-left or left-to-right<br/>
&nbsp;&nbsp;-display server&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;get image or font from this X server<br/>
&nbsp;&nbsp;-dispose method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;layer disposal method<br/>
&nbsp;&nbsp;-dither method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply error diffusion to image<br/>
&nbsp;&nbsp;-encipher filename&nbsp;&nbsp;&nbsp;convert plain pixels to cipher pixels<br/>
&nbsp;&nbsp;-encoding type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;text encoding type<br/>
&nbsp;&nbsp;-endian type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;endianness&nbsp;(MSB or LSB)&nbsp;of the image<br/>
&nbsp;&nbsp;-family name&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;render text with this font family<br/>
&nbsp;&nbsp;-features distance&nbsp;&nbsp;&nbsp;analyze image features&nbsp;(e.g. contrast, correlation)<br/>
&nbsp;&nbsp;-fill color&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;color to use when filling a graphic primitive<br/>
&nbsp;&nbsp;-filter type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;use this filter when resizing an image<br/>
&nbsp;&nbsp;-flatten&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flatten a sequence of images<br/>
&nbsp;&nbsp;-font name&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;render text with this font<br/>
&nbsp;&nbsp;-format type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image format type<br/>
&nbsp;&nbsp;-function name&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply a function to the image<br/>
&nbsp;&nbsp;-fuzz distance&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;colors within this distance are considered equal<br/>
&nbsp;&nbsp;-gravity type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical text placement<br/>
&nbsp;&nbsp;-green-primary point chromaticity green primary point<br/>
&nbsp;&nbsp;-intensity method&nbsp;&nbsp;&nbsp;&nbsp;method to generate intensity value from pixel<br/>
&nbsp;&nbsp;-intent type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of rendering intent when managing the image color<br/>
&nbsp;&nbsp;-interlace type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;type of image interlacing scheme<br/>
&nbsp;&nbsp;-interline-spacing&nbsp;&nbsp;&nbsp;value set the space between two text lines<br/>
&nbsp;&nbsp;-interpolate method&nbsp;&nbsp;pixel color interpolation method<br/>
&nbsp;&nbsp;-interword-spacing&nbsp;&nbsp;&nbsp;value set the space between two words<br/>
&nbsp;&nbsp;-kerning value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set the space between two letters<br/>
&nbsp;&nbsp;-label string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;assign a label to an image<br/>
&nbsp;&nbsp;-limit type value&nbsp;&nbsp;&nbsp;&nbsp;pixel cache resource limit<br/>
&nbsp;&nbsp;-loop iterations&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;add Netscape loop extension to your GIF animation<br/>
&nbsp;&nbsp;-mask filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;associate a mask with the image<br/>
&nbsp;&nbsp;-matte&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;store matte channel if the image has one<br/>
&nbsp;&nbsp;-mattecolor color&nbsp;&nbsp;&nbsp;&nbsp;frame color<br/>
&nbsp;&nbsp;-metric type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;measure differences between images with this metric<br/>
&nbsp;&nbsp;-monitor&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;monitor progress<br/>
&nbsp;&nbsp;-morphology method kernel<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply a morphology method to the image<br/>
&nbsp;&nbsp;-orient type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image orientation<br/>
&nbsp;&nbsp;-page geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size and location of an image canvas&nbsp;(setting)<br/>
&nbsp;&nbsp;-path path&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;write images to this path on disk<br/>
&nbsp;&nbsp;-ping&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;efficiently determine image attributes<br/>
&nbsp;&nbsp;-pointsize value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;font point size<br/>
&nbsp;&nbsp;-precision value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;maximum number of significant digits to print<br/>
&nbsp;&nbsp;-preview type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image preview type<br/>
&nbsp;&nbsp;-quality value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;JPEG/MIFF/PNG compression level<br/>
&nbsp;&nbsp;-quiet&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;suppress all warning messages<br/>
&nbsp;&nbsp;-red-primary point&nbsp;&nbsp;&nbsp;chromaticity red primary point<br/>
&nbsp;&nbsp;-regard-warnings&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pay attention to warning messages<br/>
&nbsp;&nbsp;-remap filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transform image colors to match this set of colors<br/>
&nbsp;&nbsp;-repage geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size and location of an image canvas<br/>
&nbsp;&nbsp;-respect-parentheses settings remain in effect until parenthesis boundary<br/>
&nbsp;&nbsp;-sampling-factor geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;horizontal and vertical sampling factor<br/>
&nbsp;&nbsp;-scene value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image scene number<br/>
&nbsp;&nbsp;-seed value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seed a new sequence of pseudo-random numbers<br/>
&nbsp;&nbsp;-size geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;width and height of image<br/>
&nbsp;&nbsp;-stretch type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;render text with this font stretch<br/>
&nbsp;&nbsp;-stroke color&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;graphic primitive stroke color<br/>
&nbsp;&nbsp;-strokewidth value&nbsp;&nbsp;&nbsp;graphic primitive stroke width<br/>
&nbsp;&nbsp;-style type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;render text with this font style<br/>
&nbsp;&nbsp;-synchronize&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;synchronize image to storage device<br/>
&nbsp;&nbsp;-taint&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;declare the image as modified<br/>
&nbsp;&nbsp;-texture filename&nbsp;&nbsp;&nbsp;&nbsp;name of texture to tile onto the image background<br/>
&nbsp;&nbsp;-tile-offset geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;tile offset<br/>
&nbsp;&nbsp;-treedepth value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;color tree depth<br/>
&nbsp;&nbsp;-transparent-color color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent color<br/>
&nbsp;&nbsp;-undercolor color&nbsp;&nbsp;&nbsp;&nbsp;annotation bounding box color<br/>
&nbsp;&nbsp;-units type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the units of image resolution<br/>
&nbsp;&nbsp;-verbose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print detailed information about the image<br/>
&nbsp;&nbsp;-view&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;FlashPix viewing transforms<br/>
&nbsp;&nbsp;-virtual-pixel method<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;virtual pixel access method<br/>
&nbsp;&nbsp;-weight type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;render text with this font weight<br/>
&nbsp;&nbsp;-white-point point&nbsp;&nbsp;&nbsp;chromaticity white point </p>
<p> Image Operators:<br/>
&nbsp;&nbsp;-adaptive-blur geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;adaptively blur pixels;&nbsp;decrease effect near edges<br/>
&nbsp;&nbsp;-adaptive-resize geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;adaptively resize image with data dependent triangulation<br/>
&nbsp;&nbsp;-adaptive-sharpen geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;adaptively sharpen pixels;&nbsp;increase effect near edges<br/>
&nbsp;&nbsp;-alpha option&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;on, activate, off, deactivate, set, opaque, copy<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transparent, extract, background, or shape<br/>
&nbsp;&nbsp;-annotate geometry text<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;annotate the image with text<br/>
&nbsp;&nbsp;-auto-gamma&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;automagically adjust gamma level of image<br/>
&nbsp;&nbsp;-auto-level&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;automagically adjust color levels of image<br/>
&nbsp;&nbsp;-auto-orient&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;automatically orient image<br/>
&nbsp;&nbsp;-bench iterations&nbsp;&nbsp;&nbsp;&nbsp;measure performance<br/>
&nbsp;&nbsp;-black-threshold value<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;force all pixels below the threshold into black<br/>
&nbsp;&nbsp;-blue-shift&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;simulate a scene at nighttime in the moonlight<br/>
&nbsp;&nbsp;-blur geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reduce image noise and reduce detail levels<br/>
&nbsp;&nbsp;-border geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;surround image with a border of color<br/>
&nbsp;&nbsp;-bordercolor color&nbsp;&nbsp;&nbsp;border color<br/>
&nbsp;&nbsp;-brightness-contrast geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;improve brightness&nbsp;/&nbsp;contrast of the image<br/>
&nbsp;&nbsp;-cdl filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;color correct with a color decision list<br/>
&nbsp;&nbsp;-canny geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;detect edges in the image<br/>
&nbsp;&nbsp;-charcoal radius&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;simulate a charcoal drawing<br/>
&nbsp;&nbsp;-chop geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;remove pixels from the image interior<br/>
&nbsp;&nbsp;-clamp&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;keep pixel values in range&nbsp;(0-QuantumRange)<br/>
&nbsp;&nbsp;-clip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;clip along the first path from the 8BIM profile<br/>
&nbsp;&nbsp;-clip-mask filename&nbsp;&nbsp;associate a clip mask with the image<br/>
&nbsp;&nbsp;-clip-path id&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;clip along a named path from the 8BIM profile<br/>
&nbsp;&nbsp;-colorize value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;colorize the image with the fill color<br/>
&nbsp;&nbsp;-color-matrix matrix apply color correction to the image<br/>
&nbsp;&nbsp;-connected-component connectivity<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;connected-components uniquely labeled<br/>
&nbsp;&nbsp;-contrast&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;enhance or reduce the image contrast<br/>
&nbsp;&nbsp;-contrast-stretch geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;improve contrast by&nbsp;`stretching&#8217;&nbsp;the intensity range<br/>
&nbsp;&nbsp;-convolve coefficients<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply a convolution kernel to the image<br/>
&nbsp;&nbsp;-cycle amount&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cycle the image colormap<br/>
&nbsp;&nbsp;-decipher filename&nbsp;&nbsp;&nbsp;convert cipher pixels to plain pixels<br/>
&nbsp;&nbsp;-deskew threshold&nbsp;&nbsp;&nbsp;&nbsp;straighten an image<br/>
&nbsp;&nbsp;-despeckle&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reduce the speckles within an image<br/>
&nbsp;&nbsp;-distort method args<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;distort images according to given method and args<br/>
&nbsp;&nbsp;-draw string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;annotate the image with a graphic primitive<br/>
&nbsp;&nbsp;-edge radius&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply a filter to detect edges in the image<br/>
&nbsp;&nbsp;-encipher filename&nbsp;&nbsp;&nbsp;convert plain pixels to cipher pixels<br/>
&nbsp;&nbsp;-emboss radius&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;emboss an image<br/>
&nbsp;&nbsp;-enhance&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply a digital filter to enhance a noisy image<br/>
&nbsp;&nbsp;-equalize&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;perform histogram equalization to an image<br/>
&nbsp;&nbsp;-evaluate operator value<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;evaluate an arithmetic, relational, or logical expression<br/>
&nbsp;&nbsp;-extent geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set the image size<br/>
&nbsp;&nbsp;-extract geometry&nbsp;&nbsp;&nbsp;&nbsp;extract area from image<br/>
&nbsp;&nbsp;-features distance&nbsp;&nbsp;&nbsp;analyze image features&nbsp;(e.g. contrast, correlation)<br/>
&nbsp;&nbsp;-fft&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;implements the discrete Fourier transform&nbsp;(DFT)<br/>
&nbsp;&nbsp;-flip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flip image vertically<br/>
&nbsp;&nbsp;-floodfill geometry color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;floodfill the image with color<br/>
&nbsp;&nbsp;-flop&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flop image horizontally<br/>
&nbsp;&nbsp;-frame geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;surround image with an ornamental border<br/>
&nbsp;&nbsp;-function name parameters<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply function over image values<br/>
&nbsp;&nbsp;-gamma value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;level of gamma correction<br/>
&nbsp;&nbsp;-gaussian-blur geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reduce image noise and reduce detail levels<br/>
&nbsp;&nbsp;-geometry geometry&nbsp;&nbsp;&nbsp;preferred size or location of the image<br/>
&nbsp;&nbsp;-grayscale method&nbsp;&nbsp;&nbsp;&nbsp;convert image to grayscale<br/>
&nbsp;&nbsp;-ift&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;implements the inverse discrete Fourier transform&nbsp;(DFT)<br/>
&nbsp;&nbsp;-help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print program options<br/>
&nbsp;&nbsp;-hough-lines geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;identify lines in the image<br/>
&nbsp;&nbsp;-identify&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;identify the format and characteristics of the image<br/>
&nbsp;&nbsp;-ift&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;implements the inverse discrete Fourier transform&nbsp;(DFT)<br/>
&nbsp;&nbsp;-implode amount&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;implode image pixels about the center<br/>
&nbsp;&nbsp;-lat geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;local adaptive thresholding<br/>
&nbsp;&nbsp;-layers method&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;optimize or compare image layers<br/>
&nbsp;&nbsp;-level value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;adjust the level of image contrast<br/>
&nbsp;&nbsp;-level-colors color,color<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;level image with the given colors<br/>
&nbsp;&nbsp;-linear-stretch geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;improve contrast by&nbsp;`stretching with saturation&#8217;&nbsp;the intensity range<br/>
&nbsp;&nbsp;-liquid-rescale geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;rescale image with seam-carving<br/>
&nbsp;&nbsp;-magnify&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;double the size of the image with pixel art scaling<br/>
&nbsp;&nbsp;-mean-shift geometry delineate arbitrarily shaped clusters in the image<br/>
&nbsp;&nbsp;-median geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply a median filter to the image<br/>
&nbsp;&nbsp;-mode geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;make each pixel the&nbsp;&#8216;predominant color&#8217;&nbsp;of the neighborhood<br/>
&nbsp;&nbsp;-modulate value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;vary the brightness, saturation, and hue<br/>
&nbsp;&nbsp;-monochrome&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transform image to black and white<br/>
&nbsp;&nbsp;-morphology method kernel<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply a morphology method to the image<br/>
&nbsp;&nbsp;-motion-blur geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;simulate motion blur<br/>
&nbsp;&nbsp;-negate&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;replace each pixel with its complementary color&nbsp;<br/>
&nbsp;&nbsp;-noise geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;add or reduce noise in an image<br/>
&nbsp;&nbsp;-normalize&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;transform image to span the full range of colors<br/>
&nbsp;&nbsp;-opaque color&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;change this color to the fill color<br/>
&nbsp;&nbsp;-ordered-dither NxN<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;add a noise pattern to the image with specific amplitudes<br/>
&nbsp;&nbsp;-paint radius&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;simulate an oil painting<br/>
&nbsp;&nbsp;-perceptible epsilon<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pixel value less than |epsilon| become epsilon or -epsilon<br/>
&nbsp;&nbsp;-polaroid angle&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;simulate a Polaroid picture<br/>
&nbsp;&nbsp;-posterize levels&nbsp;&nbsp;&nbsp;&nbsp;reduce the image to a limited number of color levels<br/>
&nbsp;&nbsp;-print string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;interpret string and print to console<br/>
&nbsp;&nbsp;-profile filename&nbsp;&nbsp;&nbsp;&nbsp;add, delete, or apply an image profile<br/>
&nbsp;&nbsp;-quantize colorspace reduce colors in this colorspace<br/>
&nbsp;&nbsp;-radial-blur angle&nbsp;&nbsp;&nbsp;radial blur the image<br/>
&nbsp;&nbsp;-raise value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;lighten/darken image edges to create a 3-D effect<br/>
&nbsp;&nbsp;-random-threshold low,high<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;random threshold the image<br/>
&nbsp;&nbsp;-region geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply options to a portion of the image<br/>
&nbsp;&nbsp;-render&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;render vector graphics<br/>
&nbsp;&nbsp;-resample geometry&nbsp;&nbsp;&nbsp;change the resolution of an image<br/>
&nbsp;&nbsp;-resize geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;resize the image<br/>
&nbsp;&nbsp;-roll geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;roll an image vertically or horizontally<br/>
&nbsp;&nbsp;-rotate degrees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply Paeth rotation to the image<br/>
&nbsp;&nbsp;-sample geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;scale image with pixel sampling<br/>
&nbsp;&nbsp;-scale geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;scale the image<br/>
&nbsp;&nbsp;-segment values&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;segment an image<br/>
&nbsp;&nbsp;-selective-blur geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;selectively blur pixels within a contrast threshold<br/>
&nbsp;&nbsp;-sepia-tone threshold<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;simulate a sepia-toned photo<br/>
&nbsp;&nbsp;-set property value&nbsp;&nbsp;set an image property<br/>
&nbsp;&nbsp;-shade degrees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;shade the image using a distant light source<br/>
&nbsp;&nbsp;-shadow geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;simulate an image shadow<br/>
&nbsp;&nbsp;-sharpen geometry&nbsp;&nbsp;&nbsp;&nbsp;sharpen the image<br/>
&nbsp;&nbsp;-shave geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;shave pixels from the image edges<br/>
&nbsp;&nbsp;-shear geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;slide one edge of the image along the X or Y axis<br/>
&nbsp;&nbsp;-sigmoidal-contrast geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;lightness rescaling using sigmoidal contrast enhancement<br/>
&nbsp;&nbsp;-sketch geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;simulate a pencil sketch<br/>
&nbsp;&nbsp;-solarize threshold&nbsp;&nbsp;negate all pixels above the threshold level<br/>
&nbsp;&nbsp;-sparse-color method args<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;fill in a image based on a few color points<br/>
&nbsp;&nbsp;-splice geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;splice the background color into the image<br/>
&nbsp;&nbsp;-spread amount&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;displace image pixels by a random amount<br/>
&nbsp;&nbsp;-statistic type geometry<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;replace each pixel with corresponding statistic from the neighborhood<br/>
&nbsp;&nbsp;-strip&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;strip image of all profiles and comments<br/>
&nbsp;&nbsp;-swirl degrees&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;swirl image pixels about the center<br/>
&nbsp;&nbsp;-threshold value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;threshold the image<br/>
&nbsp;&nbsp;-thumbnail geometry&nbsp;&nbsp;create a thumbnail of the image<br/>
&nbsp;&nbsp;-tile filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;tile image when filling a graphic primitive<br/>
&nbsp;&nbsp;-tint value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;tint the image with the fill color<br/>
&nbsp;&nbsp;-transform&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;affine transform image<br/>
&nbsp;&nbsp;-transparent color&nbsp;&nbsp;&nbsp;make this color transparent within the image<br/>
&nbsp;&nbsp;-transpose&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flip image vertically and rotate 90 degrees<br/>
&nbsp;&nbsp;-transverse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flop image horizontally and rotate 270 degrees<br/>
&nbsp;&nbsp;-trim&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;trim image edges<br/>
&nbsp;&nbsp;-type type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;image type<br/>
&nbsp;&nbsp;-unique-colors&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;discard all but one of any pixel color<br/>
&nbsp;&nbsp;-unsharp geometry&nbsp;&nbsp;&nbsp;&nbsp;sharpen the image<br/>
&nbsp;&nbsp;-vignette geometry&nbsp;&nbsp;&nbsp;soften the edges of the image in vignette style<br/>
&nbsp;&nbsp;-wave geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alter an image along a sine wave<br/>
&nbsp;&nbsp;-wavelet-denoise threshold<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;removes noise from the image using a wavelet transform<br/>
&nbsp;&nbsp;-white-threshold value<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;force all pixels above the threshold into white </p>
<p> Image Sequence Operators:<br/>
&nbsp;&nbsp;-affinity filename&nbsp;&nbsp;&nbsp;transform image colors to match this set of colors<br/>
&nbsp;&nbsp;-append&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;append an image sequence top to botto&nbsp;(use&nbsp;+append for left to right)<br/>
&nbsp;&nbsp;-clut&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply a color lookup table to the image<br/>
&nbsp;&nbsp;-coalesce&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;merge a sequence of images<br/>
&nbsp;&nbsp;-combine&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;combine a sequence of images<br/>
&nbsp;&nbsp;-compare&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;mathematically and visually annotate the difference between an image and its reconstruction<br/>
&nbsp;&nbsp;-complex operator&nbsp;&nbsp;&nbsp;&nbsp;perform complex mathematics on an image sequence<br/>
&nbsp;&nbsp;-composite&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;composite image<br/>
&nbsp;&nbsp;-copy geometry offset,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;copy pixels from one area of an image to another<br/>
&nbsp;&nbsp;-crop geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cut out a rectangular region of the image<br/>
&nbsp;&nbsp;-deconstruct&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;break down an image sequence into constituent parts<br/>
&nbsp;&nbsp;-evaluate-sequence operator<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;evaluate an arithmetic, relational, or logical expression<br/>
&nbsp;&nbsp;-flatten&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;flatten a sequence of images<br/>
&nbsp;&nbsp;-fx expression&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply mathematical expression to an image channel(s)<br/>
&nbsp;&nbsp;-hald-clut&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;apply a Hald color lookup table to the image<br/>
&nbsp;&nbsp;-morph value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;morph an image sequence<br/>
&nbsp;&nbsp;-mosaic&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;create a mosaic from an image sequence<br/>
&nbsp;&nbsp;-poly terms&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;build a polynomial from the image sequence and the corresponding terms&nbsp;(coefficients and degree pairs)<br/>
&nbsp;&nbsp;-process arguments&nbsp;&nbsp;&nbsp;process the image with a custom image filter<br/>
&nbsp;&nbsp;-separate&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;separate an image channel into a grayscale image<br/>
&nbsp;&nbsp;-smush geometry&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;smush an image sequence together<br/>
&nbsp;&nbsp;-write filename&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;write images to this file </p>
<p> Image Stack Operators:<br/>
&nbsp;&nbsp;-delete indexes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;delete the image from the image sequence<br/>
&nbsp;&nbsp;-duplicate count,indexes<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;duplicate an image one or more times<br/>
&nbsp;&nbsp;-insert index&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;insert last image into the image sequence<br/>
&nbsp;&nbsp;-reverse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reverse image sequence<br/>
&nbsp;&nbsp;-swap indexes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;swap two images in the image sequence </p>
<p> Miscellaneous Options:<br/>
&nbsp;&nbsp;-debug events&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;display copious debugging information<br/>
&nbsp;&nbsp;-distribute-cache port<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;distributed pixel cache spanning one or more servers<br/>
&nbsp;&nbsp;-help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print program options<br/>
&nbsp;&nbsp;-log format&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;format of debugging information<br/>
&nbsp;&nbsp;-list type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print a list of supported option arguments<br/>
&nbsp;&nbsp;-version&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print version information </p>
<p> By default, the image format of `file&#8217; is determined by its magic number. To specify a particular image format, precede the filename with an image format name and a colon (i.e. ps:image) or specify the image type as the filename suffix (i.e. image.ps). Specify &#8216;file&#8217; as &#8216;-&#8216; for standard input or output.</p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/1-imagemagick-im6-q16/">ImageMagick-im6.q16</a>(1) </p>
<h2>Copyright</h2>
<p><code>Copyright (C) 1999-2020 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/imagemagick-6-common/html/www/license.html (on debian system you may install the imagemagick-6 package) or <a rel="nofollow" href="https://www.imagemagick.org/script/license.php">https://www.imagemagick.org/script/license.php</a></code></p>
