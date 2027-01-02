---
title: "PS_new2(3)"
name: "ps_new2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_new2/"
description: "PS_new2 – Creates a new PostScript document object"
---

<p>PS_new2 – Creates a new PostScript document object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
PSDoc * PS_new2((void (*errorhandler)(PSDoc *p, int type, const char *msg), void* (*allocproc)(PSDoc *p, size_t size, const char *caller), void* (*reallocproc)(PSDoc *p, void *mem, size_t size, const char *caller), void (*freeproc)(PSDoc *p, void *mem), void *opaque)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new document instance. It does not create the file on disk or in memory. It just sets up everything. You may pass your own error handler and memory management functions. If you pass NULL values the internal default handler and functions will be used. In such case you may as well call PS_new(3).</p> <h2>RETURN VALUE</h2>
<p>Pointer to new instance of PostScript document or NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PS_new(3), PS_get_opaque(3), PS_delete(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
