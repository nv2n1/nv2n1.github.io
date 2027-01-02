---
title: "PX_new3(3)"
name: "px_new3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_new3/"
description: "PX_new3 – create new instance of Paradox file"
---

<p>PX_new3 – create new instance of Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
pxdoc_t* PX_new3(void (*errorhandler)(pxdoc_t *p, int type, const char *msg, void *para), void* (*allocproc)(pxdoc_t *p, size_t size, const char *caller), void* (*reallocproc)(pxdoc_t *p, void *mem, size_t size, const char *caller), void (*freeproc)(pxdoc_t *p, void *mem), void *errorhandler_user_data)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new instance of a Paradox file. This function, PX_new(3) or PX_new2(3) must be called before any other functions. If the caller has its own error and memory management functions they can be passed.</p>
<p>In opposition to PX_new2(3) this function has an extra parameter <b>errorhandler_user_data</b> which is a pointer to user data which is passed to the error handler function as the fourth parameter. This could be used to pass e.g. a widget pointer where error message are to be output, or a context which otherwise had to passed to the error handler through a global variable.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to an internal representation of a Paradox file or NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PX_new(3), PX_new2(3), PX_open_file(3), PX_open_fp(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
