---
title: "unifont-viewer(1)"
name: "unifont-viewer"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unifont-viewer/"
description: "unifont-viewer – View a .hex font file with a graphical user interface"
---

<p>unifont-viewer – View a .hex font file with a graphical user interface</p> <h2>SYNOPSIS</h2>
<pre><code>unifont-viewer &amp;</code></pre><h2>DESCRIPTION</h2>
<p><b>unifont-viewer</b> reads a GNU Unifont .hex file and displays glyphs in blocks of 16 by 16, 256 glyphs per screen with a graphical user interface. The .hex file is selected by opening it with the <b>File &gt; Open</b> menu item or by typing Control-O. After loading a file, a list of &quot;pages&quot; of 256 glyphs will appear in the left-hand column of the window. The first such page of glyphs in the file will appear in the main window.</p>
<p><b>unifont-viewer</b> supports glyph heights of 16, 24, and 32 pixels. The height of a .hex font file is selected under the <b>File</b> menu. The default selection is <b>Glyph Height 16.</b></p>
<p>Exit <b>unifont-viewer</b> by selecting <b>File &gt; Exit</b> or by typing Control-X.</p> <h2>FILES</h2>
<p>*.hex GNU Unifont font files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unifont-viewer</b> was written by Andrew Miller.</p> <h2>LICENSE</h2>
<p><b>unifont-viewer</b> is Copyright © 2014 Andrew Miller.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
