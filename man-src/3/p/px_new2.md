---
title: "PX_new2(3)"
name: "px_new2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_new2/"
description: "PX_new2 – create new instance of Paradox file"
---

<p>PX_new2 – create new instance of Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
pxdoc_t* PX_new2(void (*errorhandler)(pxdoc_t *p, int type, const char *msg, void *data), void* (*allocproc)(pxdoc_t *p, size_t size, const char *caller), void* (*reallocproc)(pxdoc_t *p, void *mem, size_t size, const char *caller), void (*freeproc)(pxdoc_t *p, void *mem))</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new instance of a Paradox file. This function, PX_new(3) or PX_new3(3) must be called before any other functions. If the caller has its own error and memory management functions they can be passed.</p>
<p>Calling PX_new2(3) is identical to calling PX_new3(3) with the last parameter set to NULL.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to an internal representation of a Paradox file or NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PX_new(3), PX_new3(3), PX_open_file(3), PX_open_fp(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
