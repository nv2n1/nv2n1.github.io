---
title: "PS_shading_pattern(3)"
name: "ps_shading_pattern"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_shading_pattern/"
description: "PS_shading_pattern – Create a shading pattern"
---

<p>PS_shading_pattern – Create a shading pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_shading_pattern(PSDoc *psdoc, int shading, const char *optlist)</code></pre><h2>DESCRIPTION</h2>
<p>This function creates a special type of pattern called a shading pattern. Shading patterns can be used like regular patterns but are made of a given shading previously created with <b>PS_shading(3)</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns the identifier of the pattern or zero in case of an error. The identifier is a positiv number.</p> <h2>SEE ALSO</h2>
<p>PS_shading(3), PS_begin_pattern(3), PS_end_pattern(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
