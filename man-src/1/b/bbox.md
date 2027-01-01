---

title: "bbox(1)"
name: "bbox"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bbox/"
description: "bbox – prints out the bounding box of a rawppm or rawpbm image"
---

<p>bbox – prints out the bounding box of a rawppm or rawpbm image</p> <h2>SYNOPSIS</h2>
<pre><code>bbox [-l] [-r] [-h] [-V] [rawpbmfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>bbox</b> reads a rawppm or rawpbm file and prints out the bounding box of the image (as postscript comment and in postscript points, i.e. 1/72dpi) as well as the high resolution bounding box. Input is read from standard input if no filename is specified. Example output:</p>
 <pre>	  %%BoundingBox: 12 253 829 837
	  %%HiResBoundingBox: 12.500000 253.000000 828.500000 837.00000
	  </pre> <p><b>bbox</b> has only very limited memory requirements as it reads the input line by line and thus needs to store only one picture line in memory.</p> <h2>OPTIONS</h2>
<p><b>-h | --help</b></p>
<p>Show summary of options.</p>
<p><b>-V</b></p>
<p>Show version of program.</p>
<p><b>-r</b></p>
<p>resolution of picture in dpi</p>
<p><b>-l</b></p>
<p>loose bounding box (integer bounding box is expanded by 1 point, hires bounding box is expanded by 0.5 points)</p> <h2>SEE ALSO</h2>
<p>ps2eps (1)</p> <h2>AUTHOR</h2>
<p><b>bbox</b> was written by Roland Bless.</p> <h3>ACKNOWLEDGMENTS</h3>
<p>Special thanks goes to Michael Sharpe from UCSD who suggested a lot of improvements for bbox to become more precise and robust, especially for small drawings.</p>
<p>An earlier version of this manual page was originally written by Rafael Laboissiere &lt;rafael@debian.org&gt; for the Debian system. Thank you Rafael! Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts and no Back-Cover Texts.</p> <h2>BUGS</h2>
<p>Though the code is quite small and the probability for bugs is now small, there may be some left somewhere between the lines. In case you find one, please send a short description with <b>bbox</b> version number to &lt;roland@bless.de&gt; (please allow some time to reply).</p> <h2>AUTHOR</h2>
<p><b>Roland Bless</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 Roland Bless</p>
