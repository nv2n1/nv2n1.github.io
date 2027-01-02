---
title: "unibmp2hex(1)"
name: "unibmp2hex"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unibmp2hex/"
description: "unibmp2hex – Bitmap graphics file to GNU Unifont .hex file converter"
---

<p>unibmp2hex – Bitmap graphics file to GNU Unifont .hex file converter</p> <h2>SYNOPSIS</h2>
<pre><code>unibmp2hex [-phexpage] [-iinput_file.bmp] [-ooutput_file.hex] [-w]</code></pre><h2>DESCRIPTION</h2>
<p><b>unibmp2hex</b> reads a bitmap produced by <b>unihex2bmp</b> before or after editing, and converts it back into a Unifont .hex format file. The graphics file contains a block of 256 Unicode code points arranged in a 16 by 16 grid. Each code point appears in a 32 by 32 pixel grid. Characters are 16 rows high, and 8, 16, or 31 (treated as 32) columns wide.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>Specify that the code points will be assigned to the 256 block space <i>pagenum</i> in the .hex file. If not specified, <b>unibmp2hex</b> will determine the appropriate block by reading the row and column headers. Note that &quot;page&quot; is not a standard Unicode term. It refers to an output bitmap graphics page of 16 by 16 code points. If <i>pagenum</i> is greater than FF, the block resides above the Unicode Basic Multilingual Plane. In that event, the .hex file will contain eight digit hexadecimal code points rather than the Unifont standard of four hexadecimal code points.</dd> 
<dt><b>-i</b></dt> 
<dd>Specify the input file. The default is STDIN.</dd> 
<dt><b>-o</b></dt> 
<dd>Specify the output file. The default is STDOUT.</dd> 
<dt><b>-w</b></dt> 
<dd>Force all output .hex glyphs to be 16 pixels wide rather than dual width (8 or 16 pixels).</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample usage:</p>

<p>unibmp2hex -imy_input_file.bmp -omy_output_file.hex</p> <h2>FILES</h2>
<p>*.bmp or *.wbmp graphics files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unibmp2hex</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unibmp2hex</b> is Copyright © 2007, 2008 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, except that this software does not perform extensive error checking on its input files. If they're not in the format of the original bitmapped output from <b>unihex2bmp,</b> all bets are off.</p>
<p>If the output file is for a &quot;page&quot; containing space code points and the bitmap file squares for those code points are not empty, <b>unibmp2hex</b> preserves the graphics as they are drawn.</p>
