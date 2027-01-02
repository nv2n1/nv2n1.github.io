---
title: "PS_open_file(3)"
name: "ps_open_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_open_file/"
description: "PS_open_file – Opens a file for output"
---

<p>PS_open_file – Opens a file for output</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_open_file(PSDoc *psdoc, const char *filename)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new file on disk and writes the PostScript document into it. The file will be closed when PS_close(3) is called. If <b>filename</b> is NULL, empty or `-', then the file will be created in memory and retrieved with <b>PS_get_buffer(3)</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns -1 in case of an error and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p>PS_open_fp(3), PS_open_mem(3), PS_close(3), PS_get_buffer(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
