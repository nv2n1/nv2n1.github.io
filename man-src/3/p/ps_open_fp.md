---
title: "PS_open_fp(3)"
name: "ps_open_fp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_open_fp/"
description: "PS_open_fp – Uses an already open file pointer as the output file"
---

<p>PS_open_fp – Uses an already open file pointer as the output file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_open_fp(PSDoc *psdoc, FILE *fp)</code></pre><h2>DESCRIPTION</h2>
<p>Takes the passed file pointer and uses it as an output file. The file will not be closed by PS_close(3).</p> <h2>RETURN VALUE</h2>
<p>Returns -1 in case of an error and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p>PS_open_file(3), PS_open_mem(3), PS_close(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
