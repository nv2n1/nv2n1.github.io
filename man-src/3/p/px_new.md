---
title: "PX_new(3)"
name: "px_new"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_new/"
description: "PX_new – create new instance of Paradox file"
---

<p>PX_new – create new instance of Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
pxdoc_t* PX_new()</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new instance of a Paradox file. This function or PX_new2(3) must be called before any other functions.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to an internal representation of a Paradox file or NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PX_new2(3), PX_open_file(3), PX_open_fp(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
