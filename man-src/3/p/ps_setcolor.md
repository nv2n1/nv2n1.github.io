---
title: "PS_setcolor(3)"
name: "ps_setcolor"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_setcolor/"
description: "PS_setcolor – Sets current color"
---

<p>PS_setcolor – Sets current color</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_setcolor(PSDoc *psdoc, const char *type, const char *colorspace, float c1, float c2, float c3, float c4)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the color for drawing, filling, or both. The colorspace should be one of 'gray', 'spot', 'rgb, 'cmyk', or 'pattern'. Depending on the colorspace either only the first, the first two, the first three all or remaining parameters will be used. If <b>colorspace</b> is 'pattern' then <b>c1</b> must contain the pattern id as returned by <b>PS_begin_pattern(3)</b>. If <b>colorspace</b> is 'spot' then the <b>c1</b> must contain the spot color id as returned by <b>PS_makespotcolor(3)</b> and the <b>c2</b> must contain the tint value for the color.</p>

<p>The parameter <b>type</b> can be 'fillstroke', 'fill', or 'stroke'.</p> <h2>BUGS</h2>
<p>The second parameter is currently not in any case evaluated. The color is always set for filling and drawing just as if 'both' where passed. If you want to set the color to define a spot color from it, you will have to pass 'both' or 'fill', because <b>PS_makespotcolor(3)</b> utilizes the current fill color.</p> <h2>SEE ALSO</h2>
<p>PS_begin_pattern(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
