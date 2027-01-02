---
title: "PS_get_value(3)"
name: "ps_get_value"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_get_value/"
description: "PS_get_value – Gets certain values"
---

<p>PS_get_value – Gets certain values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
float PS_get_value(PSDoc *psdoc, char *name, float modifier)</code></pre><h2>DESCRIPTION</h2>
<p>Gets several values which were set by PS_set_value(3). Parameters are by definition float values.</p>
<p>The parameter <b>modifier</b> specifies the resource for which the value is to be retrieved. This can be the id of a font or an image. It must be 0.0 if not used.</p> <h2>RETURN VALUE</h2>
<p>Returns the value of the parameter or NULL.</p> <h2>SEE ALSO</h2>
<p>PS_set_value(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
