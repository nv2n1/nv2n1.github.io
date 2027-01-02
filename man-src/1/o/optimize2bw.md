---
title: "optimize2bw(1)"
name: "optimize2bw"
section: "1"
letter: "o"
url: "/docs/linux/man/1-optimize2bw/"
description: "optimize2bw – automatic thresholder of the ExactImage toolkit"
---

<p>optimize2bw – automatic thresholder of the ExactImage toolkit</p> <h2>SYNOPSIS</h2>
<p>optimize2bw [option...] {-i | --input} input-file {-o | --output} output-file</p><p>optimize2bw --help</p><h2>DESCRIPTION</h2>
<p>ExactImage is a fast C++ image processing library. Unlike many other library frameworks it allows operation in several color spaces and bit depths natively, resulting in low memory and computational requirements.</p>
<p><b>optimize2bw</b> reads image files and performs automatic thresholding and optional scaling on the data. It is useful for long term archiving of documents that have to be stored in sub-byte black and white data to reduce storage requirements.</p> <h2>OPTIONS</h2>
<p><b>-i </b><b></b><i>file</i>, <b>--input </b><b></b><i>file</i></p>
<p>Read image from the specified file.</p>
<p><b>-o </b><b></b><i>file</i>, <b>--output </b><b></b><i>file</i></p>
<p>Save output image to the specified file.</p>
<p><b>-n</b>, <b>--denoise</b></p>
<p>Remove (“denoise”) single bit pixel noise.</p>
<p><b>-d </b><b></b><i>n</i>, <b>--dpi </b><b></b><i>n</i></p>
<p>Scale the image to the specified resolution.</p>
<p><b>-h </b><b></b><i>n</i>, <b>--high </b><b></b><i>n</i></p>
<p>Set high normalization value.</p>
<p><b>-l </b><b></b><i>n</i>, <b>--low </b><b></b><i>n</i></p>
<p>Set low normalization value.</p>
<p><b>-r </b><b></b><i>n</i>, <b>--radius </b><b></b><i>n</i></p>
<p>Set “unsharp mask” radius. The default is 0.</p>
<p><b>-s </b><b></b><i>n</i>, <b>--scale </b><b></b><i>n</i></p>
<p>Set output scale factor. The default is 1.0.</p>
<p><b>-sd </b><b></b><i>x</i>, <b>--standard-deviation </b><b></b><i>x</i></p>
<p>Set standard deviation for Gaussian distribution. The default is 0.0.</p>
<p><b>-t </b><b></b><i>n</i>, <b>--threshold </b><b></b><i>n</i></p>
<p>Set threshold value. The default is 0.</p>
<p><b>--help</b></p>
<p>Display help text and exit.</p> <h2>EXAMPLES</h2> <pre>$ optimize2bw -i logo.jpg -o logo.tif
Scale: 0</pre> <h2>SEE ALSO</h2>
<p><b>exactimage</b>(7)</p> <h2>AUTHORS</h2>
<p><b>Jakub Wilk</b> &lt;jwilk@debian.org&gt;</p>
<p>Wrote this manual page for the Debian system.</p>
<p><b></b><b>https://exactcode.com/opensource/exactimage/</b></p>
<p>This manual page incorporates texts found on the ExactImage homepage.</p> <h2>COPYRIGHT</h2>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
