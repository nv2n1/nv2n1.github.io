---
title: "set_dissolve_blender(3)"
name: "set_dissolve_blender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_dissolve_blender/"
description: "set_dissolve_blender – Enables a dissolve blender mode. Allegro game programming library."
---

<p>set_dissolve_blender – Enables a dissolve blender mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_dissolve_blender(int r, int g, int b, int a);</code></pre><h2>DESCRIPTION</h2>
<p>Enables a dissolve blender mode for combining translucent or lit truecolor pixels. Randomly replaces the colours of some pixels in the destination image with those of the source image. The number of pixels replaced depends on the alpha value (higher value, more pixels replaced; you get the idea :).</p>
 <h2>SEE ALSO</h2>
<p><b>set_trans_blender</b>(3alleg4), <b>drawing_mode</b>(3alleg4)</p>
