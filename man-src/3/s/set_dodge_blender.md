---
title: "set_dodge_blender(3)"
name: "set_dodge_blender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_dodge_blender/"
description: "set_dodge_blender – Enables a dodge blender mode. Allegro game programming library."
---

<p>set_dodge_blender – Enables a dodge blender mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_dodge_blender(int r, int g, int b, int a);</code></pre><h2>DESCRIPTION</h2>
<p>Enables a dodge blender mode for combining translucent or lit truecolor pixels. The lightness of colours in the source lighten the colours of the destination. White has the most effect; black has none.</p>
 <h2>SEE ALSO</h2>
<p><b>set_trans_blender</b>(3alleg4), <b>drawing_mode</b>(3alleg4)</p>
