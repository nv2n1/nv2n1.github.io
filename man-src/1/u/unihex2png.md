---
title: "unihex2png(1)"
name: "unihex2png"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unihex2png/"
description: "unihex2png – GNU Unifont .hex file to Portable Network Graphics converter"
---

<p>unihex2png – GNU Unifont .hex file to Portable Network Graphics converter</p> <h2>SYNOPSIS</h2>
<pre><code>unihex2png [-i input_file.hex] -o output_file.png [-p pagenum] [-r rows]</code></pre><h2>DESCRIPTION</h2>
<p><b>unihex2png</b> reads a page of 256 Unicode code points from a GNU Unifont .hex file and converts the page into a Portable Network Graphics (PNG) file. The graphics file displays the glyphs of a Unicode block of 256 code points in a 32 by 32 pixel grid, or in a 40 by 40 pixel grid if &quot;-r 32&quot; is specified. The glyphs themselves can be either 16, 24, or 32 pixels tall depending on the &quot;-r&quot; parameter. They can be 8, 16, 24, or 32 pixels wide (widths of 32 are only supported if &quot;-r 32&quot; is specified). The default page is 0; that is, the range U+0000 through U+00FF, inclusive.</p>
<p>The PNG file can be printed. It can also be edited with a graphics editor. An edited PNG file can then be re-converted into a GNU Unifont .hex file with the <b>unipng2hex</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Specify the input file. If not omitted, a Unifont .hex file is read from STDIN.</dd> 
<dt><b>-o</b></dt> 
<dd>Specify the output file.</dd> 
<dt><b>-p</b></dt> 
<dd>Extract page <i>pagenum</i> from the .hex file. The default is Page 0 (Unicode range U+0000 through U+00FF). Note that &quot;page&quot; is not a standard Unicode term. It refers to an output bitmap graphics page of 16 by 16 code points.</dd> 
<dt><b>-r</b></dt> 
<dd>Specify the <i>rows</i> of pixels in the output glyphs. Valid values are 16, 24, and 32. The default is 16 pixel rows tall.</dd> 
<dt><b>-h</b></dt> 
<dd>Print a help message of options and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample usage:</p>

<p>unihex2png -i my_input_file.hex -o my_output_file.png</p> <h2>FILES</h2>
<p>*.hex GNU Unifont font files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unihex2png</b> was written by Andrew Miller, starting by converting Paul Hardy's unihex2bmp C program to Perl.</p> <h2>LICENSE</h2>
<p><b>unihex2png</b> is Copyright © 2007 Paul Hardy, © 2013 Andrew Miller.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, but the optional pixel rows parameter is not yet supported by all other Unifont utilities. Use of glyphs taller than the default of 16 pixels is considered experimental. Currently <b>unihex2png, unipng2hex, hexdraw,</b> and <b>hex2bdf</b> tentatively support glyphs that are 16, 24, and 32 pixels tall.</p>
<p>Also, there is no extensive error checking on input files. If they're not in the format of the original GNU Unifont .hex file, all bets are off. Lines can be terminated either with line feed, or carriage return plus line feed.</p>
