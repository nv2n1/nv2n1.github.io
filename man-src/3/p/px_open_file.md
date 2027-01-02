---
title: "PX_open_file(3)"
name: "px_open_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_open_file/"
description: "PX_open_file – read a Paradox file"
---

<p>PX_open_file – read a Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_open_file(pxdoc_t *pxdoc, const char *filename)</code></pre><h2>DESCRIPTION</h2>
<p>Opens a Paradox file with the given filename. pxdoc must be created before with PX_new(3) or PX_new2(3).</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_new2(3), PX_new(3), PX_open_fp(3), PX_open_gsf(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
