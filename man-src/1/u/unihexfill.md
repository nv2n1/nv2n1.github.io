---
title: "unihexfill(1)"
name: "unihexfill"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unihexfill/"
description: "unihexfill – Generate range of Unifont 4- or 6-digit hexadecimal glyphs"
---

<p>unihexfill – Generate range of Unifont 4- or 6-digit hexadecimal glyphs</p> <h2>SYNOPSIS</h2>
<pre><code>unihexfill &lt; unassigned-ranges.txt &gt; filler-glyphs.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>unihexfill</b> is a shell script that reads a list of code point ranges from STDIN and produces filler glyphs of 4- or 6-digit code points on STDOUT.</p>
<p>The format of the input file is a combination of comment lines, single code points on a line, and start/stop pairs of code points on a line separated by a space. Comment lines start with a semicolon (';') by convention. Start and stop code points are strings of hexadecimal digits, by convention either four or six digits.</p>
<p><b>unihexfill</b> invokes <b>unihexgen</b> for each non-comment line in its input file. If a codepoint is less than or equal to &quot;FFFF&quot; (i.e., 0xFFFF), a four-digit hexadecimal number is encoded within the corresponding Unifont glyph as two digits on each of two rows. Otherwise, a six-digit hexadecimal number is encoded as three digits on each of two rows.</p> <h2>OPTIONS</h2>
<p>There are no options.</p> <h2>FILES</h2>
<p>*.txt as input; *.hex as output.</p> <h2>EXAMPLE</h2>
<p>In the Unifont source package, the file font/plane01/Makefile generates Unicode Plane 1 hexadecimal filler glyphs of unassigned code points within assigned scripts with this single-line command:</p>

<p><b>../../bin/unihexfill</b> &lt; unassigned-ranges.txt &gt; unassigned.hex</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unihexfill</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unihexfill</b> is Copyright © 2014 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, except that this software does not perform extensive error checking on its input file. Any line that appears to begin with a hexadecimal digit is fed to <b>unihexgen.</b></p>
