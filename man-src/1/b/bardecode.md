---
title: "bardecode(1)"
name: "bardecode"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bardecode/"
description: "bardecode – barcode recognition tool of the ExactImage toolkit"
---

<p>bardecode – barcode recognition tool of the ExactImage toolkit</p> <h2>SYNOPSIS</h2>
<p>bardecode [option...] file...</p><p>bardecode {-h | --help}</p><h2>DESCRIPTION</h2>
<p>ExactImage is a fast C++ image processing library. Unlike many other library frameworks it allows operation in several color spaces and bit depths natively, resulting in low memory and computational requirements.</p>
<p><b>bardecode</b> is a barcode recognition tool.</p> <h2>OPTIONS</h2>
<p><b>-t </b><b></b><i>n</i>, <b>--threshold </b><b></b><i>n</i></p>
<p>Set bi-level threshold value to <i>n</i>. The default is 150.</p>
<p><b>-c n</b>, <b>--concurrent-lines n</b></p>
<p>Set number of lines that are scanned concurrently. The default is 4.</p>
<p><b>-s </b><b></b><i>n</i>, <b>--line-skip </b><b></b><i>n</i></p>
<p>Set number of lines that are skipped. The default is 8.</p>
<p><b>-d </b><b></b><i>n</i>, <b>--directions </b><b></b><i>n</i></p>
<p>Set bitfield of directions to be scanned:</p><p>0</p>
<p>none</p>
<p>1</p>
<p>left-to-right</p>
<p>2</p>
<p>top-down</p>
<p>4</p>
<p>right-to-left</p>
<p>8</p>
<p>down-top</p>
<p>15</p>
<p>any</p>
<p>The default is 15 (any).</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p> <h2>EXAMPLES</h2> <pre>$ bardecode files/*
files/1.tif: XDM152EU-U [type: code39 at: (1094,392)]
files/2.tif: 471186080198 [type: ean13 at: (1148,32)]
files/3.tif: 06396500104997 [type: code128 at: (578,83)]</pre> <h2>SEE ALSO</h2>
<p><b>exactimage</b>(7)</p> <h2>AUTHORS</h2>
<p><b>Jakub Wilk</b> &lt;jwilk@debian.org&gt;</p>
<p>Wrote this manual page for the Debian system.</p>
<p><b></b><b>https://exactcode.com/opensource/exactimage/</b></p>
<p>This manual page incorporates texts found on the ExactImage homepage.</p> <h2>COPYRIGHT</h2>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
