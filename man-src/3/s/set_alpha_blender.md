---
title: "set_alpha_blender(3)"
name: "set_alpha_blender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_alpha_blender/"
description: "set_alpha_blender – Enables a special alpha-channel blending mode. Allegro game programming library."
---

<p>set_alpha_blender – Enables a special alpha-channel blending mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_alpha_blender();</code></pre><h2>DESCRIPTION</h2>
<p>Enables the special alpha-channel blending mode, which is used for drawing 32-bit RGBA sprites. After calling this function, you can use draw_trans_sprite() or draw_trans_rle_sprite() to draw a 32-bit source image onto any hicolor or truecolor destination. The alpha values will be taken directly from the source graphic, so you can vary the solidity of each part of the image. You can't use any of the normal translucency functions while this mode is active, though, so you should reset to one of the normal blender modes (eg. set_trans_blender()) before drawing anything other than 32-bit RGBA sprites.</p>
 <h2>SEE ALSO</h2>
<p><b>set_trans_blender</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>draw_trans_rle_sprite</b>(3alleg4), <b>set_write_alpha_blender</b>(3alleg4), <b>exalpha</b>(3alleg4), <b>exrotscl</b>(3alleg4), <b>extrans</b>(3alleg4)</p>
