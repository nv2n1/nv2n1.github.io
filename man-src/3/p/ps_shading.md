---
title: "PS_shading(3)"
name: "ps_shading"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_shading/"
description: "PS_shading – Create shading"
---

<p>PS_shading – Create shading</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_shading(PSDoc *psdoc, const char *shtype, float x0, float y0, float x1, float y1, float c1, float c2, float c3, float c4, const char *optlist)</code></pre><h2>DESCRIPTION</h2>
<p>This function creates a shading which can be used by <b>PS_shfill(3)</b> or <b>PS_shading_pattern(3)</b>. The type of shading can be either `radial' or `axial'. Each shading starts with the current fill color and ends with the given color values passed in the parameters <b>c1</b> to <b>c4</b> (see <b>PS_setcolor(3)</b> 		 for their meaning). The coordinates <b>x0</b>, <b>y0</b>, <b>x1</b>, <b>y1</b> are the start and end point of the shading. If the shading is of type `radial' the option list must also contain the parameters r0 and r1 with the radius of the start and end circle.</p>
<p>The color of the shading can be in any color space except for `pattern'.</p> <h2>RETURN VALUE</h2>
<p>Returns the identifier of the shading or zero in case of an error. The identifier is a positiv number.</p> <h2>SEE ALSO</h2>
<p>PS_shfill(3), PS_shading_pattern(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
