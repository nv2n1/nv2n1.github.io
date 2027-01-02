---
title: "PX_new_blob(3)"
name: "px_new_blob"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_new_blob/"
description: "PX_new_blob – Create new instance of Paradox blob file (deprecated)"
---

<p>PX_new_blob – Create new instance of Paradox blob file (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
pxblob_t* PX_new_blob(pxdoc_t *pxdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new instance of a Paradox blob file, which is associated to the passed database file. This function must be called before accessing any blob file.</p>
<p>This function is deprecated. Use <b>PX_set_blob_file()</b> 			and <b>PX_get_data_blob()</b> 			or <b>PX_get_data_graphic</b> instead.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a pointer to an internal representation of a Paradox blob file or NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PX_open_blob_file(3), PX_open_blob_fp(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
