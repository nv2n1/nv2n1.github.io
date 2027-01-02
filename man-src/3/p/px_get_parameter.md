---
title: "PX_get_parameter(3)"
name: "px_get_parameter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_parameter/"
description: "PX_get_parameter – Get various parameter values"
---

<p>PX_get_parameter – Get various parameter values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_get_parameter(pxdoc_t *pxdoc, const char *name, char **value)</code></pre><h2>DESCRIPTION</h2>
<p>Get the value of parameter <b>name</b>. The value is returned in the passed parameter <b>value</b>.</p>
<p>For a list a available parameter names see PX_set_parameter(3).</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_set_parameter(3), PX_get_value(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
