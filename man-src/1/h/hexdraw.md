---
title: "hexdraw(1)"
name: "hexdraw"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hexdraw/"
description: "hexdraw – Convert a GNU Unifont .hex file to and from an ASCII text file"
---

<p>hexdraw – Convert a GNU Unifont .hex file to and from an ASCII text file</p> <h2>SYNOPSIS</h2>
<pre><code>hexdraw [--height height] &lt; input-font.hex &gt; output-font.txt
hexdraw [--height height] &lt; input-font.txt &gt; output-font.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>hexdraw</b> reads a sorted GNU Unifont .hex file from STDIN and writes a two dimensional ASCII art rendering for each glyph to STDOUT. The output file can be edited with any text editor, then converted back into a .hex file. Unifont ASCII hexadecimal glyphs are 16 pixels high and can be 8, 16, 24, or 32 pixels wide.</p> <h2>OPTIONS</h2> <dl> 
<dt>--height</dt> 
<dd>By default, hexdraw expects glyphs to be 16 rows high. Alternatively, a different height of 24, 32, or 64 can be specified, for glyphs that are up to 128 columns wide by 64 rows high.</dd>
</dl> <h2>FILES</h2>
<p>*.hex GNU Unifont font files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>hexdraw</b> was written by Roman Czyborra.</p> <h2>LICENSE</h2>
<p><b>hexdraw</b> is Copyright © 1998 Roman Czyborra.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
