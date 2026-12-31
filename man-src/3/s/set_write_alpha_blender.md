---
title: "set_write_alpha_blender(3)"
name: "set_write_alpha_blender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_write_alpha_blender/"
description: "set_write_alpha_blender – Enables the special alpha-channel editing mode. Allegro game programming library."
---

<p>set_write_alpha_blender – Enables the special alpha-channel editing mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_write_alpha_blender();</code></pre><h2>DESCRIPTION</h2>
<p>Enables the special alpha-channel editing mode, which is used for drawing alpha channels over the top of an existing 32-bit RGB sprite, to turn it into an RGBA format image. After calling this function, you can set the drawing mode to DRAW_MODE_TRANS and then write draw color values (0-255) onto a 32-bit image. This will leave the color values unchanged, but alter the alpha to whatever values you are writing. After enabling this mode you can also use draw_trans_sprite() to superimpose an 8-bit alpha mask over the top of an existing 32-bit sprite.</p>
 <h2>SEE ALSO</h2>
<p><b>set_alpha_blender</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>exalpha</b>(3alleg4), <b>extrans</b>(3alleg4)</p>
