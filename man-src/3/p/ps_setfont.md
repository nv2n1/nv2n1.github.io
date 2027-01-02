---
title: "PS_setfont(3)"
name: "ps_setfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_setfont/"
description: "PS_setfont – Sets font to use for following output"
---

<p>PS_setfont – Sets font to use for following output</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_setfont(PSDoc *psdoc, int fontid, float size)</code></pre><h2>DESCRIPTION</h2>
<p>Sets a font, which has to be loaded before with PS_findfont(3). Outputting text without setting a font before results in an error.</p> <h2>SEE ALSO</h2>
<p>PS_findfont(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
