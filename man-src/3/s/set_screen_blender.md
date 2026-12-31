---
title: "set_screen_blender(3)"
name: "set_screen_blender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_screen_blender/"
description: "set_screen_blender – Enables a screen blender mode. Allegro game programming library."
---

<p>set_screen_blender – Enables a screen blender mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_screen_blender(int r, int g, int b, int a);</code></pre><h2>DESCRIPTION</h2>
<p>Enables a screen blender mode for combining translucent or lit truecolor pixels. This blender mode lightens the colour of the destination image by multiplying the inverse of the source and destination colours. Sort of like the opposite of the multiply blender mode.</p>
 <h2>SEE ALSO</h2>
<p><b>set_trans_blender</b>(3alleg4), <b>drawing_mode</b>(3alleg4)</p>
