---
title: "PS_show_xy2(3)"
name: "ps_show_xy2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_show_xy2/"
description: "PS_show_xy2 – Output text at given position"
---

<p>PS_show_xy2 – Output text at given position</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_show_xy2(PSDoc *psdoc, char *text, int xlen, float x, float y)</code></pre><h2>DESCRIPTION</h2>
<p>Output a text at the given text position. No more than <b>xlen</b> will be shown.</p> <h2>SEE ALSO</h2>
<p>PS_show_xy(3), PS_continue_text(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
