---
title: "PS_set_border_style(3)"
name: "ps_set_border_style"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_set_border_style/"
description: "PS_set_border_style – Sets border style of annotations"
---

<p>PS_set_border_style – Sets border style of annotations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_set_border_style(PSDoc *psdoc, const char *style, float width)</code></pre><h2>DESCRIPTION</h2>
<p>Annotations like the starting points of links are surounded by a rectancle. This function sets the appearance and width of the border line. <b>style</b> can be `solid' or `dashed'.</p> <h2>SEE ALSO</h2>
<p>PS_set_border_color(3), PS_set_border_dash(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
