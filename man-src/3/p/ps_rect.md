---
title: "PS_rect(3)"
name: "ps_rect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_rect/"
description: "PS_rect – Draws a rectangle"
---

<p>PS_rect – Draws a rectangle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_rect(PSDoc *psdoc, float x, float y, float width, float height)</code></pre><h2>DESCRIPTION</h2>
<p>Draws a rectangle with its lower left corner at (<b>x</b>, <b>y</b>). The rectangle starts and ends in its lower left corner. If this function is called outside a path it will start a new path. If it is called within a path it will add the rectangle as a subpath. If the last drawing operation does not end in the lower left corner then there will be a gab in the path.</p> <h2>SEE ALSO</h2>
<p>PS_cirle(3), PS_arc(3), PS_lineto(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
