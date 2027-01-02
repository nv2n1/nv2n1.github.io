---
title: "unigencircles(1)"
name: "unigencircles"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unigencircles/"
description: "unigencircles – Add dashed combining circles to a unifont.hex file"
---

<p>unigencircles – Add dashed combining circles to a unifont.hex file</p> <h2>SYNOPSIS</h2>
<pre><code>unigencircles combining.txt nonprinting.hex &lt; unifont.hex &gt; unifont-circles.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>unigencircles</b> reads a unifont.hex file from STDIN, adds dashed combining circles to the hex strings for code points listed in &quot;combining.txt&quot; but not listed in &quot;nonprinting.hex&quot;, and writes the revised set of glyphs in unifont.hex format to STDOUT. The resulting combining character glyphs show the dashed combining circles that appear in The Unicode Standard code charts.</p>
<p>For each code point listed in the &quot;combining.txt&quot; file but not listed in the &quot;nonprinting.hex&quot; file, <b>unigencircles</b> will superimpose a single-width dashed circle in glyphs that are single-width (i.e., their hex glyph strings are 32 characters long) and will superimpose a double-width dashed circle in glyphs that are double-width (i.e., their hex glyph strings are 64 characters long).</p> <h2>EXAMPLE</h2>
<p>unigencircles combining.txt nonprinting.hex &lt; unifont.hex &gt; unifont-circles.hex</p> <h2>FILES</h2>
<p>*.hex files for Unifont glyph data</p>
<p><b>font/ttfsrc/combining.txt</b> for combining code points</p>
<p><b>font/plane00/nonprinting.hex</b> for non-printing code points</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unigencircles</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unigencircles</b> is Copyright © 2013 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, except that this software does not perform extensive error checking on its input files.</p>
