---
title: "set_luminance_blender(3)"
name: "set_luminance_blender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_luminance_blender/"
description: "set_luminance_blender – Enables a luminance blender mode. Allegro game programming library."
---

<p>set_luminance_blender – Enables a luminance blender mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_luminance_blender(int r, int g, int b, int a);</code></pre><h2>DESCRIPTION</h2>
<p>Enables a luminance blender mode for combining translucent or lit truecolor pixels. Applies the luminance of the source to the destination. The colour of the destination is not affected.</p>
 <h2>SEE ALSO</h2>
<p><b>set_trans_blender</b>(3alleg4), <b>drawing_mode</b>(3alleg4)</p>
