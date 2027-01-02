---
title: "empty-page(1)"
name: "empty-page"
section: "1"
letter: "e"
url: "/docs/linux/man/1-empty-page/"
description: "empty-page – empty page detector of the ExactImage toolkit"
---

<p>empty-page – empty page detector of the ExactImage toolkit</p> <h2>SYNOPSIS</h2>
<p>empty-page [option...] {-i | --input} input-file</p><p>empty-page {-h | --help}</p><h2>DESCRIPTION</h2>
<p>ExactImage is a fast C++ image processing library. Unlike many other library frameworks it allows operation in several color spaces and bit depths natively, resulting in low memory and computational requirements.</p>
<p><b>empty-page</b> counts dark pixels of a black and white image and decides with a threshold whether the page is most probably empty, and thus can be removed from the image processing stream.</p> <h2>OPTIONS</h2>
<p><b>-i </b><b></b><i>file</i>, <b>--input </b><b></b><i>file</i></p>
<p>Read image from the specified file.</p>
<p><b>-m </b><b></b><i>n</i>, <b>--margin </b><b></b><i>n</i></p>
<p>Set width of border margin to skip. For speed reasons, the margin has to be a multiple of 8. The default is 16.</p>
<p><b>-p </b><b></b><i>x</i>, <b>--percentage </b><b></b><i>x</i></p>
<p>Set fraction of permissible dark pixels. The default is 0.05 (5%).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p> <h2>EXAMPLES</h2> <pre>$ empty-page -i test.tif
The image has 75461 dark pixels from a total of 1060992 (7.11231%).
non-empty</pre> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if the image is mostly white, 1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>exactimage</b>(7)</p> <h2>AUTHORS</h2>
<p><b>Jakub Wilk</b> &lt;jwilk@debian.org&gt;</p>
<p>Wrote this manual page for the Debian system.</p>
<p><b></b><b>https://exactcode.com/opensource/exactimage/</b></p>
<p>This manual page incorporates texts found on the ExactImage homepage.</p> <h2>COPYRIGHT</h2>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
