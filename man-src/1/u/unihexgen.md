---
title: "unihexgen(1)"
name: "unihexgen"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unihexgen/"
description: "unihexgen – Generate Unifont 4- or 6-digit hexadecimal glyphs"
---

<p>unihexgen – Generate Unifont 4- or 6-digit hexadecimal glyphs</p> <h2>SYNOPSIS</h2>
<pre><code>unihexgen startpoint endpoint</code></pre><h2>DESCRIPTION</h2>
<p><b>unihexgen</b> produces unifont.hex entries in the Unicode code point range <i>startpoint</i> to <i>endpoint</i> (specified as the two command-line arguments). Output is to STDOUT. If a codepoint is less than or equal to &quot;FFFF&quot; (i.e., 0xFFFF), a four-digit hexadecimal number is encoded within the corresponding Unifont glyph as two digits on each of two rows. Otherwise, a six-digit hexadecimal number is encoded as three digits on each of two rows.</p> <h2>OPTIONS</h2>
<p>There are no options.</p> <h2>FILES</h2>
<p>*.hex as output.</p> <h2>EXAMPLE</h2>
<p>To generate the Private Use Area glyphs in the Unicode range U+E000..U+F8FF, invoke unihexgen with these arguments:</p>

<p><b>unihexgen</b> e000 f8ff</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unihexgen</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unihexgen</b> is Copyright © 2013 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, except that this software does not perform extensive error checking on its command-line arguments. If they're not in the format of the original bitmapped output from <b>unihexgen,</b> all bets are off.</p>
