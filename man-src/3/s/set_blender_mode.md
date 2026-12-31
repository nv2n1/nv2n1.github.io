---
title: "set_blender_mode(3)"
name: "set_blender_mode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_blender_mode/"
description: "set_blender_mode – Specifies a custom set of truecolor blender routines. Allegro game programming library."
---

<p>set_blender_mode – Specifies a custom set of truecolor blender routines. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_blender_mode(BLENDER_FUNC b15, b16, b24, int r, g, b, a);</code></pre><h2>DESCRIPTION</h2>
<p>Specifies a custom set of truecolor blender routines, which can be used to implement whatever special interpolation modes you need. This function shares a single blender between the 24 and 32-bit modes.</p>
 <h2>SEE ALSO</h2>
<p><b>set_blender_mode_ex</b>(3alleg4), <b>set_trans_blender</b>(3alleg4), <b>color_map</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>draw_lit_sprite</b>(3alleg4), <b>drawing_mode</b>(3alleg4)</p>
