---
title: "unihex2bmp(1)"
name: "unihex2bmp"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unihex2bmp/"
description: "unihex2bmp – GNU Unifont .hex file to bitmap graphics file converter"
---

<p>unihex2bmp – GNU Unifont .hex file to bitmap graphics file converter</p> <h2>SYNOPSIS</h2>
<pre><code>unihex2bmp [-phexpage] [-iinput_file.hex] [-ooutput_file.bmp] [-f] [-w]</code></pre><h2>DESCRIPTION</h2>
<p><b>unihex2bmp</b> reads a GNU Unifont .hex file Unicode page of 256 code points and converts the page into a Microsoft Windows Bitmap (.bmp) or Wireless Bitmap (.wbmp) file. The bitmap file displays the glyphs of a Unicode block of 256 code points in a 32 by 32 pixel grid. The glyphs themselves must be 16 rows high, and 8, 16, 24, or 31 (encoded as 32) columns wide. The default page is 0; that is, the range U+0000 through U+00FF.</p>
<p>The bitmap can be printed. It can also be edited with a bitmap editor. An edited bitmap can then be re-converted into a GNU Unifont .hex file with the <b>unibmp2hex</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>Extract page <i>hexpage</i> from the .hex file. The default is Page 0 (Unicode range U+0000 through U+00FF). Note that &quot;page&quot; is not a standard Unicode term. It refers to an output bitmap graphics page of 16 by 16 code points.</dd> 
<dt><b>-i</b></dt> 
<dd>Specify the input file. The default is STDIN.</dd> 
<dt><b>-o</b></dt> 
<dd>Specify the output file. The default is STDOUT.</dd> 
<dt><b>-f</b></dt> 
<dd>&quot;Flip&quot; (transpose) the grid, swapping rows and columns from the Unicode standard orientation.</dd> 
<dt><b>-w</b></dt> 
<dd>Produce a Wireless Bitmap format file instead of a Microsoft Windows Bitmap file.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample usage:</p>

<p>unihex2bmp -imy_input_file.hex -omy_output_file.bmp</p> <h2>FILES</h2>
<p>*.hex GNU Unifont font files</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unihex2bmp</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unihex2bmp</b> is Copyright © 2007 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, except that this software does not perform extensive error checking on its input files. If they're not in the format of the original GNU Unifont .hex file, all bets are off. Lines can be terminated either with line feed, or carriage return plus line feed.</p>
