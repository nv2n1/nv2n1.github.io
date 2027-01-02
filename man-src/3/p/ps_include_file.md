---
title: "PS_include_file(3)"
name: "ps_include_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_include_file/"
description: "PS_include_file – Include external PostScript file"
---

<p>PS_include_file – Include external PostScript file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_include_file(PSDoc *psdoc, const char *filename)</code></pre><h2>DESCRIPTION</h2>
<p>Reads an external file with raw PostScript code.</p> <h2>RETURN VALUE</h2>
<p>Returns -1 in case of error and otherwise 0.</p> <h2>SEE ALSO</h2>
<p>PS_begin_page(3), PS_end_page(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
