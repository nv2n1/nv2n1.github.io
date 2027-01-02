---
title: "unicoverage(1)"
name: "unicoverage"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unicoverage/"
description: "unicoverage – Print coverage of each Unicode Script"
---

<p>unicoverage – Print coverage of each Unicode Script</p> <h2>SYNOPSIS</h2>
<pre><code>unicoverage [-iinput-file] [-ooutput-file] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>unicoverage</b> reads a GNU Unifont .hex font and uses data in <b>coverage.dat</b> (which must reside in the current directory). The output is the percent coverage of each script listed in the coverage.dat file. The Unicode code points in the input .hex file must be in ascending order.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Specify the input file. The default is STDIN.</dd> 
<dt><b>-n</b></dt> 
<dd>Print the number of glyphs in each range instead of a percentage count.</dd> 
<dt><b>-o</b></dt> 
<dd>Specify the output file. The default is STDOUT.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample usage:</p>

<p>unicoverage &lt; unifont.hex &gt;coverage.txt</p> <h2>FILES</h2>
<p>coverage.dat, *.hex GNU Unifont files.</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unicoverage</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unicoverage</b> is Copyright © 2007, 2008 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known real bugs exist, except that this software does not perform extensive error checking on its input files.</p>
