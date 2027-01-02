---
title: "unifontpic(1)"
name: "unifontpic"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unifontpic/"
description: "unifontpic – Convert GNU Unifont .hex input to a bitmap image of the whole font"
---

<p>unifontpic – Convert GNU Unifont .hex input to a bitmap image of the whole font</p> <h2>SYNOPSIS</h2>
<pre><code>unifontpic [-dnnn] [-l] [-t] [-Pplane] &lt; input-font.hex &gt; output-font.bmp</code></pre><h2>DESCRIPTION</h2>
<p><b>unifontpic</b> reads a GNU Unifont .hex file from STDIN and writes a two dimensional rendering for each glyph to STDOUT. The output displays an entire Unicode plane of 65,536 glyphs as one large graphic image, showing a grid of 256 glyphs by 256 glyphs as the default, or (at your option) a long version of 16 glyphs across by 4,096 glyphs down.</p>
<p>Input can be one or more files in Unifont .hex format. They don't have to be sorted, as <b>unifontpic</b> will populate the entire glyph array of 65,536 code points before writing its output. The input glyph code points should all be unique, as feeding in duplicate code points will produce unpredictable results. Use <b>unidup (1)</b> on a sorted input of .hex files to guarantee no code point duplication.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Specify a Dots per Inch (DPI) resolution of <i>nnn.</i> For example, specifying -d120 will encode the bitmap graphics file output as having a resolution of 120 DPI.</dd> 
<dt><b>-l</b></dt> 
<dd>Produce a long chart, 16 glyphs wide by 4,096 glyphs tall. The default is a wide chart, 256 glyphs wide by 256 glyphs tall.</dd> 
<dt><b>-t</b></dt> 
<dd>Use tiny numbers for the row and column code point labels. Tiny numbers are on a 4 by 5 pixel grid. Only tiny code point labels appear on the long chart variant; this option only has effect for wide charts (the default, of 256 by 256 glyphs). If this option is not specified for the default 256-by-256 grid, row and column code point labels are taken from Unifont's glyphs for `0' to `9' and `A' to `F'.</dd> 
<dt><b>-P</b></dt> 
<dd>Print a chart for Unicode plane number <i>plane</i>. The default is Plane 0, the Unicode Basic Multilingual Plane (BMP). The range of Unicode plane range is 0 through 17, inclusive. The plane number is printed on the chart title line.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Sample usage:</p>

<p>cat *.hex | unifontpic -d120 &gt; unifontpic.bmp</p>
<p>To generate a bitmap that shows combining circles, from the <b>font/</b> subdirectory:</p>

<p>sort plane00/*.hex | unigencircles ttfsrc/combining.txt | unifontpic -d120 &gt;unifontpic.bmp</p> <h2>FILES</h2>
<p>*.hex GNU Unifont font files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unifontpic</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unifontpic</b> is Copyright © 2013 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
