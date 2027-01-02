---
title: "PX_delete(3)"
name: "px_delete"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_delete/"
description: "PX_delete – Deletes instance of Paradox file"
---

<p>PX_delete – Deletes instance of Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
void PX_delete(pxdoc_t *pxdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Deletes a Paradox file but does not close it. Deleting means to free all allocated memory but not closing the file descriptor.</p> <h2>SEE ALSO</h2>
<p>PX_new(3), PX_new2(3), PX_open_file(3), PX_open_fp(3), PX_close(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
