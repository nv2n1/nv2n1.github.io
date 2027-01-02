---
title: "jp2dump(1)"
name: "jp2dump"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jp2dump/"
description: "jp2dump – Print JPEG2000 metadata."
---

<p>jp2dump – Print JPEG2000 metadata.</p> <h2>DESCRIPTION</h2>
<p>usage: <b>-c</b> [-h] [-x] [-s] [-c LEVEL] filename</p>
<p>Print JPEG2000 metadata.</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>filename</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-x</b>, <b>--noxml</b></dt> 
<dd>suppress XML (default: False)</dd> 
<dt><b>-s</b>, <b>--short</b></dt> 
<dd>only print box id, offset, and length (default: False)</dd> 
<dt><b>-c</b> LEVEL, <b>--codestream</b> LEVEL</dt> 
<dd>Level of codestream information. 0 suppresses all details, 1 prints the main header, 2 prints the full codestream. (default: [1])</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>jp2dump</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>jp2dump</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info jp2dump</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
