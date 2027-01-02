---
title: "PS_circle(3)"
name: "ps_circle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_circle/"
description: "PS_circle – Draws a circle"
---

<p>PS_circle – Draws a circle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_circle(PSDoc *psdoc, float x, float y, float radius)</code></pre><h2>DESCRIPTION</h2>
<p>Draws a circle with its middle point at (<b>x</b>, <b>y</b>). The circle starts and ends at position (<b>x</b>+<b>radius</b>, <b>y</b>). If this function is called outside a path it will start a new path. If it is called within a path it will add the circle as a subpath. If the last drawing operation does not end in point (<b>x</b>+<b>radius</b>, <b>y</b>) then there will be a gab in the path.</p> <h2>SEE ALSO</h2>
<p>PS_arc(3), PS_arcn(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
