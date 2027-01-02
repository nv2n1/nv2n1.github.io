---
title: "PS_create_gstate(3)"
name: "ps_create_gstate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_create_gstate/"
description: "PS_create_gstate – Creates a new graphic state"
---

<p>PS_create_gstate – Creates a new graphic state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_create_gstate(PSDoc *psdoc, const char *optlist)</code></pre> <h2>RETURN VALUE</h2>
<p>Returns the identifier of the graphic state or zero in case of an error. The identifier is a positiv number.</p> <h2>SEE ALSO</h2>
<p>PS_set_gstate(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
