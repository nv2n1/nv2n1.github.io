---
title: "PX_get_recordsize(3)"
name: "px_get_recordsize"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_recordsize/"
description: "PX_get_recordsize – Returns size of a record in bytes in a Paradox file"
---

<p>PX_get_recordsize – Returns size of a record in bytes in a Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_get_recordsize(pxdoc_t *pxdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Returns the size of a record in bytes in a Paradox file.</p> <h2>RETURN VALUE</h2>
<p>Returns number on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_get_num_records(3), PX_get_fields(3), PX_get_field(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
