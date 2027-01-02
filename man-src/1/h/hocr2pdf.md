---
title: "hocr2pdf(1)"
name: "hocr2pdf"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hocr2pdf/"
description: "hocr2pdf – hOCR to PDF converter of the ExactImage toolkit"
---

<p>hocr2pdf – hOCR to PDF converter of the ExactImage toolkit</p> <h2>SYNOPSIS</h2>
<p>hocr2pdf [option...] {-i | --input} input-file {-o | --output} output-file</p><p>hocr2pdf {-h | --help}</p><h2>DESCRIPTION</h2>
<p>ExactImage is a fast C++ image processing library. Unlike many other library frameworks it allows operation in several color spaces and bit depths natively, resulting in low memory and computational requirements.</p>
<p><b>hocr2pdf</b> creates well layouted, searchable PDF files from hOCR (annotated HTML) input obtained from an OCR system.</p> <h2>OPTIONS</h2>
<p><b>-i </b><b></b><i>file</i>, <b>--input </b><b></b><i>file</i></p>
<p>Read image from the specified file. Note that input hOCR is read from the standard input.</p>
<p><b>-o </b><b></b><i>file</i>, <b>--output </b><b></b><i>file</i></p>
<p>Save output PDF to the specified file.</p>
<p><b>-n</b>, <b>--no-image</b></p>
<p>Don't place the image over the text. By default the text layer is hidden behind the image.</p>
<p><b>-s</b>, <b>--sloppy-text</b></p>
<p>Sloppily place text, group words, do not draw single glyphs.</p>
<p><b>-r </b><b></b><i>n</i>, <b>--resolution </b><b></b><i>n</i></p>
<p>Override resolution of the input image to <i>n</i> dpi. The default resolution (if not specified in the input file) is 300 dpi.</p>
<p><b>--quality</b></p>
<p>Quality setting used for writing compressed images. Integer range 0-100, the default is 75</p>
<p><b>--compress</b></p>
<p>Compression method for writing images e.g. ascii85, hex, flate, jpeg, jpeg2000, ... Default based on bit-depth</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p> <h2>EXAMPLE</h2> <pre>$ hocr2pdf -i scan.tiff -o test.pdf &lt; cuneiform-out.hocr</pre> <h2>SEE ALSO</h2>
<p><b>exactimage</b>(7)</p> <h2>AUTHORS</h2>
<p><b>Jakub Wilk</b> &lt;jwilk@debian.org&gt;</p>
<p>Wrote this manual page for the Debian system.</p>
<p><b></b><b>https://exactcode.com/opensource/exactimage/</b></p>
<p>This manual page incorporates texts found on the ExactImage homepage.</p> <h2>COPYRIGHT</h2>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
