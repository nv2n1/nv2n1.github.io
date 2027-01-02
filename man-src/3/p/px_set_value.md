---
title: "PX_set_value(3)"
name: "px_set_value"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_set_value/"
description: "PX_set_value – Sets various float parameters"
---

<p>PX_set_value – Sets various float parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_set_value(pxdoc_t *pxdoc, const char *name, float value)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the float parameter <b>name</b> to the value <b>value</b>.</p>
<dl> 
<dt>numprimkeys</dt> 
<dd>The number of primary keys. Paradox databases always use the first 'numprimkeys' fields for the primary index.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p><b>PX_get_value(3)</b>, <b>PX_set_parameter(3)</b> 		</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
