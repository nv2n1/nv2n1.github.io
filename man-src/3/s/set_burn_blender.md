---
title: "set_burn_blender(3)"
name: "set_burn_blender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_burn_blender/"
description: "set_burn_blender – Enables a burn blender mode. Allegro game programming library."
---

<p>set_burn_blender – Enables a burn blender mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_burn_blender(int r, int g, int b, int a);</code></pre><h2>DESCRIPTION</h2>
<p>Enables a burn blender mode for combining translucent or lit truecolor pixels. Here the lightness values of the colours of the source image reduce the lightness of the destination image, darkening the image.</p>
 <h2>SEE ALSO</h2>
<p><b>set_trans_blender</b>(3alleg4), <b>drawing_mode</b>(3alleg4)</p>
