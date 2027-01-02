---
title: "bdfimplode(1)"
name: "bdfimplode"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bdfimplode/"
description: "bdfimplode – Convert a BDF font into GNU Unifont .hex format"
---

<p>bdfimplode – Convert a BDF font into GNU Unifont .hex format</p> <h2>SYNOPSIS</h2>
<pre><code>bdfimplode &lt; input-font.bdf &gt; output-font.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>bdfimplode</b> reads a BDF font from STDOUT and writes GNU Unifont .hex conversion of the font to STDOUT.</p> <h2>FILES</h2>
<p>*.bdf font files</p> <h2>SEE ALSO</h2>
<p><b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>bdfimplode</b> was written by Roman Czyborra.</p> <h2>LICENSE</h2>
<p><b>bdfimplode</b> is Copyright © 1998 Roman Czyborra.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p><b>bdfimplode</b> was written to read a BDF file created by the <b>hex2bdf</b> script. It will not properly handle other BDF files with differing bounding boxes.</p>
