---
title: "PX_get_fields(3)"
name: "px_get_fields"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_fields/"
description: "PX_get_fields – Returns array of field definitions in Paradox file"
---

<p>PX_get_fields – Returns array of field definitions in Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
pxfield_t *PX_get_fields(pxdoc_t *pxdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Returns the meta data of all fields. This function is identical to the call of PX_get_field(3) with a record number 0, but you should for further releases not rely on it. Sie PX_get_field(3) for a definition of pxfield_t.</p> <h2>RETURN VALUE</h2>
<p>Returns pointer to field array on success and NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PX_get_record(3), PX_get_field(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
