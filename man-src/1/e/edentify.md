---
title: "edentify(1)"
name: "edentify"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edentify/"
description: "edentify – image indentifiction tool of the ExactImage toolkit"
---

<p>edentify – image indentifiction tool of the ExactImage toolkit</p> <h2>SYNOPSIS</h2>
<p>edentify [{-f | --format} format-string] [-v | --verbose] file...</p><p>edentify {-h | --help}</p><h2>DESCRIPTION</h2>
<p>ExactImage is a fast C++ image processing library. Unlike many other library frameworks it allows operation in several color spaces and bit depths natively, resulting in low memory and computational requirements.</p>
<p><b>edentify</b> is is a command line frontend for the image processing library and mimics ImageMagick's <b>identify</b>. It is used to identify images, that is print the codec, pixel dimensions, resolution and physical sizes (if any resolution is specified in the image data) as well as the color space.</p> <h2>OPTIONS</h2>
<p><b>-f </b><b></b><i>format-string</i>, <b>--format </b><b></b><i>format-string</i></p>
<p>Set a user-defined format string. You can use the following format characters:</p><p>%d</p>
<p>directory</p>
<p>%f</p>
<p>filename</p>
<p>%t</p>
<p>filename without extension</p>
<p>%e</p>
<p>filename extension</p>
<p>%i</p>
<p>path (directory + filename)</p>
<p>%w</p>
<p>width</p>
<p>%h</p>
<p>height</p>
<p>%q</p>
<p>quantum depth</p>
<p>%x</p>
<p>x resolution</p>
<p>%y</p>
<p>y resolution</p>
<p>%z</p>
<p>image depth</p>
<p>%P</p>
<p>page width and height</p>
<p>%%</p>
<p>literal percent character</p>
<p>t</p>
<p>new line character</p>
<p>n</p>
<p>new line character</p>
<p>r</p>
<p>carriage return character</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Make the output more verbose.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p> <h2>EXAMPLES</h2> <pre>$ edentify lenea.tiff
lenea.tiff: TIFF 512x512 24 bits, 3 channels</pre> <h2>SEE ALSO</h2>
<p><b>exactimage</b>(7)</p> <h2>AUTHORS</h2>
<p><b>Jakub Wilk</b> &lt;jwilk@debian.org&gt;</p>
<p>Wrote this manual page for the Debian system.</p>
<p><b></b><b>https://exactcode.com/opensource/exactimage/</b></p>
<p>This manual page incorporates texts found on the ExactImage homepage.</p> <h2>COPYRIGHT</h2>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
