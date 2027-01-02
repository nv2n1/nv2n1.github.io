---
title: "PS_set_parameter(3)"
name: "ps_set_parameter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_set_parameter/"
description: "PS_set_parameter – Sets certain parameters"
---

<p>PS_set_parameter – Sets certain parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_set_parameter(PSDoc *psdoc, char *name, char *value)</code></pre><h2>DESCRIPTION</h2>
<p>Sets several parameters which are used by many functions. Parameters are by definition string values. If a parameter value is of the form name=value it is called a resource. Resources are frequently used to set e.g. afm or pfb files.</p> <h2>SEE ALSO</h2>
<p>PS_get_parameter(3), PS_set_value(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
