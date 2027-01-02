---
title: "PS_set_border_dash(3)"
name: "ps_set_border_dash"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_set_border_dash/"
description: "PS_set_border_dash – Sets length of dashes for border of annotations"
---

<p>PS_set_border_dash – Sets length of dashes for border of annotations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_set_border_dash(PSDoc *psdoc, float black, float white)</code></pre><h2>DESCRIPTION</h2>
<p>Annotations like the starting points of links are surounded by a rectancle. This function sets the black and white portion of a dashed border line.</p> <h2>SEE ALSO</h2>
<p>PS_set_border_style(3), PS_set_border_color(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
