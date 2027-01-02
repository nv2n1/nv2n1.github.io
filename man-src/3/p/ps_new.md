---
title: "PS_new(3)"
name: "ps_new"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_new/"
description: "PS_new – Creating a new PostScript document object"
---

<p>PS_new – Creating a new PostScript document object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
PSDoc * PS_new(void)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new document instance. This function internally calls PS_new2(3) with all parameters set to NULL. If you do not take care of error handling and memory management yourself, this function should be used for conveniece.</p>
 <h2>RETURN VALUE</h2>
<p>Pointer to new instance of PostScript document or NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PS_new2(3), PS_delete(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
