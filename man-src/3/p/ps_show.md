---
title: "PS_show(3)"
name: "ps_show"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_show/"
description: "PS_show – Output text at current position"
---

<p>PS_show – Output text at current position</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_show(PSDoc *psdoc, char *text)</code></pre><h2>DESCRIPTION</h2>
<p>Output a text at the current text position. The text must be null terminated. The function will issue an error if no font was set before with PS_setfont(3). See PS_show2(3) for a more detailed description of parameters evaluated by this function.</p>
 <h2>SEE ALSO</h2>
<p>PS_show2(3), PS_setfont(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
