---
title: "unipng2hex(1)"
name: "unipng2hex"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unipng2hex/"
description: "unipng2hex – Portable Network Graphics to GNU Unifont .hex file converter"
---

<p>unipng2hex – Portable Network Graphics to GNU Unifont .hex file converter</p> <h2>SYNOPSIS</h2>
<pre><code>unipng2hex -i input_file.png [-o output_file.hex] [-w width]</code></pre><h2>DESCRIPTION</h2>
<p><b>unipng2hex</b> reads a PNG file produced by <b>unihex2png</b> before or after editing, and converts it back into a Unifont .hex format file. The PNG file contains a block of 256 Unicode code points arranged in a 16 by 16 grid. Each code point appears in a 32 by 32 or a 40 by 40 pixel grid. Characters are either 16, 24 or 32 pixel rows high, depending on the &quot;-r&quot; parameter specified by <b>unihex2png.</b> They can be 8, 16, 24, or 32 pixel columns wide (widths of 32 are only supported for 32 pixel row tall characters).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Specify the input file.</dd> 
<dt><b>-o</b></dt> 
<dd>Specify the output file. If omitted, a file in the Unifont .hex format is written to STDOUT.</dd> 
<dt><b>-w</b></dt> 
<dd>Specify the minimum width of the output glyphs. Valid values are 16, 24, <br/> and 32. The default is no minimum width.</dd> 
<dt><b>-h</b></dt> 
<dd>Print a help message of options and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample usage:</p>

<p>unipng2hex -i my_input_file.png -o my_output_file.hex</p> <h2>FILES</h2>
<p>*.png graphics files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unipng2hex</b> was written by Andrew Miller, starting by converting Paul Hardy's <b>unibmp2hex</b> C program to Perl.</p> <h2>LICENSE</h2>
<p><b>unipng2hex</b> is Copyright © 2007, 2008 Paul Hardy, © 2013 Andrew Miller.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, but the optional pixel rows parameter is not yet supported by all other Unifont utilities. Use of glyphs taller than the default of 16 pixels is considered experimental. Currently <b>unihex2png, unipng2hex, hexdraw,</b> and <b>hex2bdf</b> tentatively support glyphs that are 16, 24, and 32 pixels tall.</p>
<p>Also, this software does not perform extensive error checking on its input files. If they're not in the format of the original PNG output from <b>unihex2png,</b> all bets are off.</p>
<p>If the output file is for a &quot;page&quot; containing space code points and the PNG file squares for those code points are not empty, <b>unipng2hex</b> preserves the graphics as they are drawn.</p>
<p><b>unipng2hex</b> is designed to work with black and white pixels; do not use other colors.</p>
