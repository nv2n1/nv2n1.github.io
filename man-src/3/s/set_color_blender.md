---
title: "set_color_blender(3)"
name: "set_color_blender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_color_blender/"
description: "set_color_blender – Enables a color blender mode. Allegro game programming library."
---

<p>set_color_blender – Enables a color blender mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_color_blender(int r, int g, int b, int a);</code></pre><h2>DESCRIPTION</h2>
<p>Enables a color blender mode for combining translucent or lit truecolor pixels. Applies only the hue and saturation of the source image to the destination image. The luminance of the destination image is not affected.</p>
 <h2>SEE ALSO</h2>
<p><b>set_trans_blender</b>(3alleg4), <b>drawing_mode</b>(3alleg4)</p>
