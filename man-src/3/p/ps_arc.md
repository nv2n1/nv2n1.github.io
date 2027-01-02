---
title: "PS_arc(3)"
name: "ps_arc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_arc/"
description: "PS_arc – Draws an arc counterclockwise"
---

<p>PS_arc – Draws an arc counterclockwise</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_arc(PSDoc *psdoc, float x, float y, float radius, float alpha, float beta)</code></pre><h2>DESCRIPTION</h2>
<p>Draws a portion of a circle with its middle point at (<b>x</b>, <b>y</b>). The arc starts at an angle of <b>alpha</b> and ends at an angle of <b>beta</b>. It is drawn counterclockwise. The subpath added to the current path starts on the arc at angle <b>alpha</b> and ends on the arc at angle <b>beta</b>.</p>
 <h2>SEE ALSO</h2>
<p>PS_arcn(3), PS_circle(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
