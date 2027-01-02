---
title: "PX_set_tablename(3)"
name: "px_set_tablename"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_set_tablename/"
description: "PX_set_tablename – Set name of table"
---

<p>PX_set_tablename – Set name of table</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
int PX_set_tablename(pxdoc_t *pxdoc, const char *name)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the name of the table as stored in the header of the database file. You probably will call this function after PX_create_fp(3) because it leaves the name empty. This function is a short cut for PX_set_parameter(pxdoc, &quot;tablename&quot;, name) and is deprecated.</p> <h2>RETURN VALUE</h2>
<p>Returns a value &lt; 0 in case of an error, otherwise 0.</p> <h2>SEE ALSO</h2>
<p><b>PX_create_fp(3)</b>, <b>PX_set_parameter(3)</b> 		</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
