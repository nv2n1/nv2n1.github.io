---
title: "PS_moveto(3)"
name: "ps_moveto"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_moveto/"
description: "PS_moveto – Sets current point"
---

<p>PS_moveto – Sets current point</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_moveto(PSDoc *psdoc, float x, float y)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the current point to new coordinates. If this is the first call of PS_moveto(3) after a previous path has been ended then it will start a new path. If this function is called in the middle of a path it will just set the current point and start a subpath.</p> <h2>SEE ALSO</h2>
<p>PS_lineto(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
