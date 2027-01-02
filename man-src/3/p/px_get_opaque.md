---
title: "PX_get_opaque(3)"
name: "px_get_opaque"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_opaque/"
description: "PX_get_opaque – return data passed to error handler"
---

<p>PX_get_opaque – return data passed to error handler</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
void * PX_get_opaque(pxdoc_t *pxdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Calling the error handler will pass user data to it as specified with <b>PX_new3(3)</b>. The pointer to this user data can be retrieve with this function.</p>
 <h2>RETURN VALUE</h2>
<p>Returns pointer to user data on success and NULL on failure or if the user data is NULL.</p> <h2>SEE ALSO</h2>
<p>PX_new(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
