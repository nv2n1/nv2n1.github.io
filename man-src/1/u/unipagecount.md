---
title: "unipagecount(1)"
name: "unipagecount"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unipagecount/"
description: "unipagecount – Count the assigned code points in a GNU Unifont .hex file"
---

<p>unipagecount – Count the assigned code points in a GNU Unifont .hex file</p> <h2>SYNOPSIS</h2>
<pre><code>unipagecount [-Pplane] [-ppagenum] [-h|-l]</code></pre><h2>DESCRIPTION</h2>
<p><b>unipagecount</b> reads a GNU Unifont .hex file from STDIN and prints a 16 by 16 grid of the number of defined code points in each 256 character block within a Unicode plane to STDOUT. Code points proceed from left to right, then top to bottom. In all planes, code points U+*FFFE and U+*FFFF are not expected in the input hex file; they are reserved and always counted as being present in a plane.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b></dt> 
<dd>Select a Unicode plane, from 0 through 16, inclusive. If not specified, <b>unipagecount</b> defaults to Plane 0 (the Basic Multilingual Plane).</dd> 
<dt><b>-p</b></dt> 
<dd>Just print information on one 256 code point &quot;page&quot; rather than the entire Basic Multilingual Plane. This prints a 16 by 16 table with an asterisk in every code point that has an assigned glyph.</dd> 
<dt><b>-h</b></dt> 
<dd>Print an HTML table with color-coded cell background colors instead of a plain text table.</dd> 
<dt><b>-l</b></dt> 
<dd>[The letter &quot;l&quot;]: Print hyperlinks to font bitmaps in the HTML table. To create the bitmaps themselves, use the <b>unihex2bmp</b> program. The bitmaps are assumed to be in the directory &quot;bmp/&quot;.</dd>
</dl> <h2>FILES</h2>
<p>*.hex GNU Unifont font files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unipagecount</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unipagecount</b> is Copyright © 2007, 2014 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, except that this software does not perform extensive error checking on its input files. If they're not in the format of the original GNU Unifont .hex file, all bets are off.</p>
