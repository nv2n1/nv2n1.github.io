---
title: "econvert(1)"
name: "econvert"
section: "1"
letter: "e"
url: "/docs/linux/man/1-econvert/"
description: "econvert – image converter of the ExactImage toolkit"
---

<p>econvert – image converter of the ExactImage toolkit</p> <h2>SYNOPSIS</h2>
<p>econvert [option...] [{-i | --input} input-file...] [{-o | --output} output-file...]</p><p>econvert {-h | --help}</p><h2>DESCRIPTION</h2>
<p>ExactImage is a fast C++ image processing library. Unlike many other library frameworks it allows operation in several color spaces and bit depths natively, resulting in low memory and computational requirements.</p>
<p><b>econvert</b> is a command line frontend for the image processing library and mimics ImageMagick's convert. However econvert syntax is not compatible with convert.</p> <h2>OPTIONS</h2> <h3>Input/output</h3>
<p><b>-i </b><b></b><i>file</i>, <b>--input </b><b></b><i>file</i></p>
<p>Read image from the specified file. Optionally, filenames can be prefixed with format name, e.g. jpg:- or raw:rgb8-dump.</p>
<p><b>-o </b><b></b><i>file</i>, <b>--output </b><b></b><i>file</i></p>
<p>Save output image to the specified file. Optionally, filenames can be prefixed with format name, e.g. jpg:- or raw:rgb8-dump.</p>
<p><b>-a </b><b></b><i>file</i>, <b>--append </b><b></b><i>file</i></p>
<p>Append output image to the specified file. Existing image must have the same width as the appended one. Optionally, filenames can be prefixed with format name, e.g. jpg:- or raw:rgb8-dump.</p>
<p><b>--compress </b><b></b><i>method</i></p>
<p>Use the specified compression method for writing images, e.g. G3, G4, Zip, ... The default depends on the output format.</p>
<p><b>--decompress </b><b></b><i>method</i></p>
<p>Use the specified decompression method for reading images.</p>
<p><b>--quality </b><b></b><i>n</i></p>
<p>Use the specified quality used for writing compressed images. Valid values are integers from 0 to 100. The default is 75.</p>
<p><b>--resolution </b><b></b><i>xdpi</i><b> </b><b></b><i>[ydpi]</i></p>
<p>Set metadata resolution.</p>
<p><b>--size </b><b></b><i>width</i><b> </b><b></b><i>height</i></p>
<p>Set image dimensions for raw images.</p>
<p><b>--split </b><b></b><i>file...</i></p>
<p>Split the image in Y-direction into multiple images.</p> <h3>Scaling, cropping, transformations</h3>
<p><b>--bicubic-scale </b><b></b><i>x</i></p>
<p>Scale image data with bi-cubic filter. Use scale factor <i>x</i>.</p>
<p><b>--bilinear-scale </b><b></b><i>x</i></p>
<p>Scale image data with bi-linear filter. Use scale factor <i>x</i>.</p>
<p><b>--box-scale </b><b></b><i>x</i></p>
<p>(Down)scale image data with box filter. Use scale factor <i>x</i>.</p>
<p><b>--ddt-scale </b><b></b><i>x</i></p>
<p>Scale image data with data dependent triangulation. Use scale factor <i>x</i>.</p>
<p><b>--nearest-scale </b><b></b><i>x</i></p>
<p>Scale image data to nearest neighbour. Use scale factor <i>x</i>.</p>
<p><b>--scale </b><b></b><i>x</i></p>
<p>Scale image data using a method suitable for specified factor <i>x</i>.</p>
<p><b>--thumbnail </b><b></b><i>x</i></p>
<p>Quick and dirty down-scale for a thumbnail. Use scale factor <i>x</i>.</p>
<p><b>--crop </b><b></b><i>x</i><b> </b><b></b><i>y</i><b> </b><b></b><i>w</i><b> </b><b></b><i>h</i></p>
<p>Crop the specified area out of the image.</p>
<p><b>--fast-auto-crop</b></p>
<p>Fast auto crop.</p>
<p><b>--flip</b></p>
<p>Flip the image vertically.</p>
<p><b>--flop</b></p>
<p>Flip the image horizontally.</p>
<p><b>--rotate </b><b></b><i>n</i></p>
<p>Rotate the image <i>n</i> degrees.</p> <h3>Colors</h3>
<p><b>--brightness </b><b></b><i>x</i></p>
<p>Change the image brightness.</p>
<p><b>--contrast </b><b></b><i>x</i></p>
<p>Change the image contrast.</p>
<p><b>--saturation </b><b></b><i>x</i></p>
<p>Change the image saturation.</p>
<p><b>--lightness </b><b></b><i>x</i></p>
<p>Change the image lightness.</p>
<p><b>--hue </b><b></b><i>x</i></p>
<p>Change the image hue.</p>
<p><b>--negate</b></p>
<p>Negate the image.</p>
<p><b>--gamma </b><b></b><i>x</i></p>
<p>Change the image gamma.</p>
<p><b>--normalize</b></p>
<p>Transform the image to span the full color range.</p>
<p><b>--colorspace colorspace</b></p>
<p>Convert image colorspace. Valid values are: BW, BILEVEL, GRAY, GRAY1, GRAY2, GRAY4, RGB, YUV and CYMK.</p>
<p><b>--floyd-steinberg </b><b></b><i>n</i></p>
<p>Perform Floyd-Steinberg dithering using <i>n</i> shades.</p>
<p><b>--riemersma </b><b></b><i>n</i></p>
<p>Perform Riemersma dithering using <i>n</i> shades.</p> <h3>Filters</h3>
<p><b>--blur stdev</b></p>
<p>Perform gaussian blur with standard deviation <i>stdev</i>.</p>
<p><b>--deinterlace</b></p>
<p>Shuffle every 2nd line.</p>
<p><b>--edge</b></p>
<p>Detect edges.</p>
<p><b>--convolve </b><b></b><i>x11</i><b> </b><b></b><i>x12</i><b> </b><b></b><i>...</i><b> </b><b></b><i>x1n</i><b> </b><b></b><i>...</i><b> </b><b></b><i>xn1</i><b> </b><b></b><i>xn2</i><b> </b><b></b><i>...</i><b> </b><b></b><i>xnn</i></p>
<p>Convolve the image using the specified convolution matrix.</p> <h3>Drawing</h3>
<p><b>--foreground </b><b></b><i>color</i></p>
<p>Set foreground color.</p>
<p><b>--background </b><b></b><i>color</i></p>
<p>Set background color.</p>
<p><b>--font </b><b></b><i>font</i></p>
<p>Use the specified font for drawing text.</p>
<p><b>--text-rotation </b><b></b><i>n</i></p>
<p>Use the specified text rotation.</p>
<p><b>--text </b><b></b><i>x1</i><b> </b><b></b><i>y1</i><b> </b><b></b><i>height</i><b> </b><b></b><i>text</i></p>
<p>Draw text.</p>
<p><b>--stroke-width </b><b></b><i>n</i></p>
<p>Set stroke width for vector primitives.</p>
<p><b>--line </b><b></b><i>x1</i><b> </b><b></b><i>y1</i><b> </b><b></b><i>x2</i><b> </b><b></b><i>y2</i></p>
<p>Draw a line.</p> <h3>Help</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p> <h2>EXAMPLES</h2> <h3>Basics</h3>
<p>Image data must be read using <b>-i</b> or <b>--input</b>, processing routines are selected by their name with two leading dashes (e.g. <b>--rotate</b>) and at any point the data might be written into a file with <b>-o</b> or <b>--output</b>, for example:</p>
 <pre>econvert -i lenea.tiff --box-scale 0.5 -o medium.png --box-scale 0.5 -o little.png</pre> <h3>Lossless transformations of JPEG files</h3>
<p>The library delays image decoding as much as possible and provides lossless algorithms to work on compressed data (such as JPEGs) directly:</p>
 <pre>econvert -i AV220-Scan.JPG --resolution 300x300 -o 1.jpg --rotate 90 -o 2.jpg --rotate 180 -o 3.jpg --rotate -90 -o 4.jpg --flip -o 5.jpg --flop -o 6.jpg --scale 0.25 -o thumb.jpg</pre> <p>In this example 1.jpg will be created from the original JPEG DCT coefficients, those coefficients will be rearranged and 2.jpg, 3.jpg, 4.jpg, 5.jpg and 6.jpg will be written without any additional loss in quality. Only at the end, for image thumb.jpg, the DCT will actually be decoded — but due to the accelerated JPEG scaling only partially.</p> <h3>Thumbnails of bi-level images</h3>
<p>When 1 bit, black and white, images are scaled down, the output often looks bad, as the library algorithms always operate in the color-space the image data is stored in. To work around this problem, the colorspace must be changed (e.g. to 8 bit gray) before applying the box scaler. At the end the result might be converted back to just a few shades of gray such as 2 or 4 bit:</p>
 <pre>econvert -i avision-bw-scan.pbm --colorspace gray8 --box-scale 0.125 --colorspace gray2 -o thumb.png</pre> <h3>Faster JPEG down-scaling</h3>
<p>If you don't care about quality, only about throughput, you can force nearest neighbor scaling by just specifying a scale factor the JPEG decoder can accelerate (½, ¼, or 1/8) and apply the remaining scaling manually. To achieve faster scaling with the effective factor 1/3:</p>
 <pre>econvert -i big.jpg --scale .5 --nearest-scale 0.66 -o thumb.jpg</pre> <h3>Working with digital camera RAW data</h3>
<p>Wide range of digital camera RAW formats is supported. Usually decoding of RAW data should be transparent and automatic, however some formats also are also valid TIFF files and the embedded thumbnail might be picked by in favour of the actual RAW content. This this cases the dcraw decoder can explicitly be requested with the decoder prefix of the input parameter:</p>
 <pre>econvert -i dcraw:img_0123.cr2 ...</pre> <p>To quickly extract the embedded thumbnail preview, specify thumb as decompression method before the image is loaded:</p>
 <pre>econvert --decompress thumb -i dcraw:img_0123.cr2 ...</pre> <h3>Loading arbitrary raw data</h3>
<p>It is possible to load arbitrary raw data via the raw: codec specification; color-depth (colorspace) and size for the raw data have to be explicitly specified:</p>
 <pre>econvert --size 1696x32 --colorspace rgb8 -i raw:data-file ...</pre> <h2>SEE ALSO</h2>
<p><b>exactimage</b>(7)</p> <h2>AUTHORS</h2>
<p><b>Jakub Wilk</b> &lt;jwilk@debian.org&gt;</p>
<p>Wrote this manual page for the Debian system.</p>
<p><b></b><b>https://exactcode.com/opensource/exactimage/</b></p>
<p>This manual page incorporates texts found on the ExactImage homepage.</p> <h2>COPYRIGHT</h2>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
