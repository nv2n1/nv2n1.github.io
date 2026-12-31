---

title: "pst2dii(1)"
name: "pst2dii"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pst2dii/"
description: "pst2dii – extract email messages from an MS Outlook .pst file in DII load format"
---

<p>pst2dii – extract email messages from an MS Outlook .pst file in DII load format</p> <h2>SYNOPSIS</h2>
<pre><code>pst2dii [-B bates-prefix] [-O dii-output-file] [-V] [-b bates-number] [-c bates-color] [-d debug-file] -f ttf-font-file [-h] [-o output-directory] pstfilename</code></pre><h2>OPTIONS</h2>
<p>-B <i>bates-prefix</i></p>
<p>Sets the bates prefix string. The bates sequence number is appended to this string, and printed on each page.</p>
<p>-O <i>dii-output-file</i></p>
<p>Name of the output DII load file.</p>
<p>-V</p>
<p>Show program version. Subsequent options are then ignored.</p>
<p>-b <i>bates-number</i></p>
<p>Starting bates sequence number. The default is zero.</p>
<p>-c <i>bates-color</i></p>
<p>Font color for the bates stamp on each page, specified as 6 hex digits as rrggbb values. The default is ff0000 for bright red.</p>
<p>-d <i>debug-file</i></p>
<p>Specify name of debug log file. The log file is now an ascii file, instead of the binary file used in previous versions.</p>
<p>-f <i>ttf-font-file</i></p>
<p>Specify name of a true type font file. This should be a fixed pitch font.</p>
<p>-h</p>
<p>Show summary of options. Subsequent options are then ignored.</p>
<p>-o <i>output-directory</i></p>
<p>Specifies the output directory. The directory must already exist.</p> <h2>DESCRIPTION</h2>
<p><b>pst2dii</b> reads the email messages from an MS Outlook .pst file and produces a DII load file that may be used to import message summaries into a Summation DII system. The DII output file contains references to the image and attachment files in the output directory.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 by 510 Software Group &lt;carl@five-ten-sg.com&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>You should have received a copy of the GNU General Public License along with this program; see the file COPYING. If not, please write to the Free Software Foundation, 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>VERSION</h2>
<p>0.6.76</p>
