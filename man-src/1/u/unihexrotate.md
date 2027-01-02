---
title: "unihexrotate(1)"
name: "unihexrotate"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unihexrotate/"
description: "unihexrotate – rotate Unifont hex glyphs in quarter turn increments"
---

<p>unihexrotate – rotate Unifont hex glyphs in quarter turn increments</p> <h2>SYNOPSIS</h2>
<pre><code>unihexrotate [-n quarter-turns] [input-font.hex] &gt; output-font.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>unihexrotate</b> reads a GNU Unifont .hex format file named on the command line, or from stdin if no filename is given. If a number of quarter turns is specified, it rotates each glyph clockwise by that number of quarter turns, or counterclockwise if the number is negative. The resulting modified .hex file is written to stdout. The format of a .hex file is described in the <b>unifont</b>(5) man page.</p>
<p>If the number of quarter turns is not specified, <b>unihexrotate</b> will rotate each glyph by a default value of one quarter turn (i.e., 90 degrees) clockwise.</p>
<p><b>unihexrotate</b> only supports Unifont .hex files with glyphs that are 8 columns and 16 columns wide. If an 8-column glyph is rotated, it is first centered within a 16-column glyph so the rotation will be performed on a 16-by-16 pixel glyph. One additional use of this program is that a glyph can be converted from 8 columns wide to 16 columns wide by specifying a rotation of 0 quarter turns.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
<dd>Specify an integer number of quarter turn clockwise rotations to perform, typically as &quot;-n 0&quot; through &quot;-n 3&quot; (alternatively as &quot;-n=0&quot; through &quot;-n=3&quot;) for rotations of 0, 90, 180, or 270 degrees, respectively. Negative values will perform counterclockwise rotations by the specified number of quarter turns.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This example extracts the Mongolian glyphs in the &quot;unifont-base.hex&quot; file (located in the &quot;font/plane00&quot; directory) and pipes them to <b>unihexrotate</b> to rotate by the default amount of one quarter turn clockwise (i.e., by 90 degrees). The basic Mongolian glyphs are in the Unicode range U+1800 through U+18AF. The original glyphs in &quot;unifont-base.hex&quot; are drawn for horizontal rendering (as per the Unicode Standard). The output rotated glyphs are suitable for rendering Mongolian in its traditional vertical form. Because no filename is specified to <b>unihexrotate</b> in this example, its input is taken from stdin.</p>

<p>grep &quot;^18[0-A]&quot; unifont-base.hex | <b>unihexrotate</b> &gt; vertical.hex</p>
<p>The next example reverses the rotation performed above, by one quarter turn counterclockwise. In this example, the input filename &quot;vertical.hex&quot; is specified.</p>

<p><b>unihexrotate</b> -n -1 vertical.hex &gt; horizontal.hex</p> <h2>FILES</h2>
<p>Unifont .hex format input and output files.</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unihexrotate</b> was written by David Corbett.</p> <h2>LICENSE</h2>
<p><b>unihexrotate</b> is Copyright © 2019 David Corbett.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
