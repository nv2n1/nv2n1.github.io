---
title: "PX_close(3)"
name: "px_close"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_close/"
description: "PX_close – Closes instance of Paradox file"
---

<p>PX_close – Closes instance of Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
void PX_close(pxdoc_t *pxdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Closes a Paradox file. Do not confuse this function with <b>PX_delete(3)</b> which has to be called after <b>PX_close(3)</b> to free all resources used for the database. <b>PX_close(3)</b> closes the associated file if it was opened by pxlib. If the database file was opened with <b><a href="/docs/linux/man/3-fopen/">fopen</a>(3)</b> it must be closed with <b>flcose(3)</b> by the calling application.</p> <h2>SEE ALSO</h2>
<p>PX_new(3), PX_new2(3), PX_open_file(3), PX_open_fp(3), PX_delete(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
