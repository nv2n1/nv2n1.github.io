---
title: "PS_makespotcolor(3)"
name: "ps_makespotcolor"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_makespotcolor/"
description: "PS_makespotcolor – Create a spotcolor"
---

<p>PS_makespotcolor – Create a spotcolor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_makespotcolor(PSDoc *psdoc, const char *name, int reserved)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a spot color from the current fill color. The fill color must be a gray, rgb, or cmyk color. The spot color id returned by this functions must be passed to <b>PS_setcolor(3)</b> 			as the fourth parameter.</p> <h2>RETURN VALUE</h2>
<p>The id of the new spot color or 0 in case of an error.</p> <h2>SEE ALSO</h2>
<p>PS_setcolor(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
