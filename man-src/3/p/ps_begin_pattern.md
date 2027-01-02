---
title: "PS_begin_pattern(3)"
name: "ps_begin_pattern"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_begin_pattern/"
description: "PS_begin_pattern – Starts a new pattern"
---

<p>PS_begin_pattern – Starts a new pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_begin_pattern(PSDoc *psdoc, float width, float height, float xstep, float ystep, int painttype)</code></pre><h2>DESCRIPTION</h2>
<p>A pattern can be thought of like a color for drawing and filling. Actually, <b>PS_setcolor</b> is used to apply a pattern. The pattern itself has given dimension an a stepping in horizontal and vertical direction. The stepping comes into effect when the area to be fill is larger than the pattern itself. In such a case the pattern will be repeated with a distance of <b>xstep</b> in horizontal and <b>ystep</b> in vertical direction.</p>
<p>Each call of <b>PS_begin_pattern</b> must be accompanied by a call to <b>PS_end_pattern(3)</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns identifier of the pattern or zero in case of an error. The identifier is a positiv number greater 0.</p> <h2>SEE ALSO</h2>
<p>PS_end_pattern(3), PS_set_color(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
