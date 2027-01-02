---
title: "PS_shfill(3)"
name: "ps_shfill"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_shfill/"
description: "PS_shfill – Draws a shading"
---

<p>PS_shfill – Draws a shading</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_shfill(PSDoc *psdoc, int shading)</code></pre><h2>DESCRIPTION</h2>
<p>Draws the shading whose id is passed in parameter <b>shading</b>. The name of the function is somewhat misleading. It does not fill an area like <b>PS_fill(3)</b> 			but simply draws the shading without any bounding box. If you want to restrict the schading to a certain area, then you will have to call <b>PS_clip(3)</b> before.</p>
<p>Using <b>PS_shfill(3)</b> is often easier than creating a shading pattern with <b>PS_shading_pattern(3)</b>and using it for filling.</p> <h2>SEE ALSO</h2>
<p>PS_shading(3), PS_shading_pattern(3), PS_clip(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
