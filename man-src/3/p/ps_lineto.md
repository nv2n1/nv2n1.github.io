---
title: "PS_lineto(3)"
name: "ps_lineto"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_lineto/"
description: "PS_lineto – Draws a line"
---

<p>PS_lineto – Draws a line</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_lineto(PSDoc *psdoc, float x, float y)</code></pre><h2>DESCRIPTION</h2>
<p>Adds a straight line from the current point to the given coordinates to the current path. Use PS_moveto(3) to set the starting point of the line.</p> <h2>SEE ALSO</h2>
<p>PS_moveto(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
