---
title: "unigenwidth(1)"
name: "unigenwidth"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unigenwidth/"
description: "unigenwidth – Generate C code for POSIX wcwidth and wcswidth functions"
---

<p>unigenwidth – Generate C code for POSIX wcwidth and wcswidth functions</p> <h2>SYNOPSIS</h2>
<pre><code>unigenwidth unifont.hex combining.txt &gt; wccode.c</code></pre><h2>DESCRIPTION</h2>
<p><b>unigenwidth</b> reads a collection of glyphs in Unifont's .hex format, then reads a list of combining characters as a hexadecimal list. From these two files, it produces C code to implement the POSIX <b><a href="/docs/linux/man/3-wcwidth/">wcwidth</a>(3)</b> and <b><a href="/docs/linux/man/3-wcswidth/">wcswidth</a>(3)</b> functions. The format of these definitions is based upon POSIX 1003.1-2008 System Interfaces, pages 2251 and 2241, respectively.</p> <h2>EXAMPLE</h2>
<p>Sample usage:</p>

<p>unigenwidth unifont.hex combining.txt &gt; wccode.c</p> <h2>FILES</h2>
<p>*.hex files for Unifont glyph data; combining.txt for combining code points.</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unigenwidth</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unigenwidth</b> is Copyright © 2013 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, except that this software does not perform extensive error checking on its input files.</p>
