---
title: "hex2bdf(1)"
name: "hex2bdf"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hex2bdf/"
description: "hex2bdf – Convert a GNU Unifont .hex file into a BDF font"
---

<p>hex2bdf – Convert a GNU Unifont .hex file into a BDF font</p> <h2>SYNOPSIS</h2>
<pre><code>hex2bdf [options] &lt; input-font.hex &gt; output-font.bdf</code></pre><h2>DESCRIPTION</h2>
<p><b>hex2bdf</b> reads a sorted GNU Unifont .hex file (sorted with the Unix <b>sort</b> utility) from STDIN and writes a BDF version of the font to STDOUT.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> &quot;font-name&quot;</dt> 
<dd>Specify the target font name. If omitted, the default font name &quot;Unifont&quot; is assigned.</dd> 
<dt><b>-v</b> &quot;font-version&quot;</dt> 
<dd>Specify the target font version. If omitted, the default version &quot;1.0&quot; is assigned.</dd> 
<dt><b>-c</b> &quot;font-copyright&quot;</dt> 
<dd>Specify the target font copyright information. The default is the null string.</dd> 
<dt><b>-r</b> <i>pixel-rows</i></dt> 
<dd>Specify how many pixel rows tall a glyph is. The default is the traditional Unifont 16 rows of pixels. This is an addition to support <b>unihex2png(1)</b> and <b>unipng2hex(1),</b> which allow designing glyphs that are 16, 24, or 32 pixel rows tall.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample usage:</p>

<p>hex2bdf -f &quot;Unifont&quot; -c &quot;(C) 2013...&quot; unifont.hex &gt; unifont.bdf</p> <h2>FILES</h2>
<p>*.hex GNU Unifont font files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>hex2bdf</b> was written by Roman Czyborra.</p> <h2>LICENSE</h2>
<p><b>hex2bdf</b> is Copyright © 1998 Roman Czyborra.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist. Support for glyph heights other than 16 pixels is brand new and has not been extensively tested.</p>
