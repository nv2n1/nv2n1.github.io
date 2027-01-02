---
title: "PX_create_file(3)"
name: "px_create_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_create_file/"
description: "PX_create_file – create a new Paradox file"
---

<p>PX_create_file – create a new Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_create_file(pxdoc_t *pxdoc, pxfield_t *fields, int numfields, const char *filename, int type)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new Paradox database with the given filename. This functions internally calls <b>PX_create_fp(3)</b> 			after the file was opened. The file is opened in `w+' mode.</p>
<p>The table name will be set to the filename be default. It can be overwritten by calling PX_set_parameter(3) afterwards.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_new2(3), PX_new(3), PX_create_fp(3), PX_set_parameter(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
