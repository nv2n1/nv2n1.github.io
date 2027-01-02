---
title: "PS_get_parameter(3)"
name: "ps_get_parameter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_get_parameter/"
description: "PS_get_parameter – Gets certain parameters"
---

<p>PS_get_parameter – Gets certain parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
char *PS_get_parameter(PSDoc *psdoc, char *name, float modifier)</code></pre><h2>DESCRIPTION</h2>
<p>Gets several parameters which were set by PS_set_parameter(3). Parameters are by definition string values. This function cannot be used to retrieve resources which were also set by PS_set_parameter(3).</p> <h2>RETURN VALUE</h2>
<p>Returns the value of the parameter or NULL.</p> <h2>SEE ALSO</h2>
<p>PS_set_parameter(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
