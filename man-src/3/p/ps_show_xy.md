---
title: "PS_show_xy(3)"
name: "ps_show_xy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_show_xy/"
description: "PS_show_xy – Output text at given position"
---

<p>PS_show_xy – Output text at given position</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_show_xy(PSDoc *psdoc, char *text, float x, float y)</code></pre><h2>DESCRIPTION</h2>
<p>Output a text at the given text position. The text must be null terminated. The function will issue an error if no font was set before with PS_setfont(3)</p> <h2>SEE ALSO</h2>
<p>PS_show(3), PS_show_xy2(3), PS_setfont(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
