---
title: "unifont1per(1)"
name: "unifont1per"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unifont1per/"
description: "unifont1per – Create BMP glyph files from GNU Unifont .hex file"
---

<p>unifont1per – Create BMP glyph files from GNU Unifont .hex file</p> <h2>SYNOPSIS</h2>
<pre><code>unifont1per &lt; input_file.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>unifont1per</b> reads a GNU Unifont .hex file and for each code point in the file, creates an output Bitmapped Graphics (&quot;.bmp&quot;) file in the current directory. The filename for each output file is &quot;U+<i>codepoint</i>.bmp&quot;, where <i>codepoint</i> is the Unicode codepoint for the glyph.</p>
<p>Each glyph entry in a Unifont .hex file is expected to be 16 rows tall, and can be 8, 16, 24, or 32 pixels wide. The glyph sizes in output files are determined on a glyph-by-glyph basis.</p>
<p>This program can be of use in extracting individual glyphs to display in a document or on a web page.</p>
<p><b>WARNING!</b> This program generates one output file per code point that appears in the input stream. If you feed this program a file with 1000 code points, it will generate 1000 files in your current directory.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>FILES</h2>
<p>*.hex GNU Unifont font files, read from standard input</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unifont1per</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unifont1per</b> is Copyright © 2017 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, except that this software does not perform extensive error checking on its input files. If they're not in the format of the original GNU Unifont .hex file, all bets are off. Lines can be terminated either with line feed, or carriage return plus line feed.</p>
