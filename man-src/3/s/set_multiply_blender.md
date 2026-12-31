---
title: "set_multiply_blender(3)"
name: "set_multiply_blender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_multiply_blender/"
description: "set_multiply_blender – Enables a multiply blender mode. Allegro game programming library."
---

<p>set_multiply_blender – Enables a multiply blender mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_multiply_blender(int r, int g, int b, int a);</code></pre><h2>DESCRIPTION</h2>
<p>Enables a multiply blender mode for combining translucent or lit truecolor pixels. Combines the source and destination images, multiplying the colours to produce a darker colour. If a colour is multiplied by white it remains unchanged; when multiplied by black it also becomes black.</p>
 <h2>SEE ALSO</h2>
<p><b>set_trans_blender</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>exalpha</b>(3alleg4)</p>
