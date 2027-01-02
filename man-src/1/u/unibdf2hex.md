---
title: "unibdf2hex(1)"
name: "unibdf2hex"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unibdf2hex/"
description: "unibdf2hex – Convert BDF font glyphs into Unifont .hex glyphs"
---

<p>unibdf2hex – Convert BDF font glyphs into Unifont .hex glyphs</p> <h2>SYNOPSIS</h2>
<pre><code>unibdf2hex &lt; input-font.bdf &gt; output-font.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>unibdf2hex</b> reads a BDF font file, extracting selected code points and printing them on stdout in Unifont .hex format. This program was used to extract CJK ideographs from the 16x16 version of Wen Quan Yi's BDF font. Currently the program is hard-coded to only extract those code points that comprise the &quot;wqy.hex&quot; source font file used to build &quot;unifont.hex&quot; but this source code could easily be modified.</p> <h2>FILES</h2>
<p>*.hex GNU Unifont font files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unibdf2hex</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unibdf2hex</b> is Copyright © 2008 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
