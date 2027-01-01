---
title: "rotate_scaled_sprite_v_flip_lit(3)"
name: "rotate_scaled_sprite_v_flip_lit"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rotate_scaled_sprite_v_flip_lit/"
description: "rotate_scaled_sprite_v_flip_lit – Rotates, stretches and flips a sprite. Allegro game programming library."
---

<p>rotate_scaled_sprite_v_flip_lit – Rotates, stretches and flips a sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void rotate_scaled_sprite_v_flip_lit(BITMAP *bmp, BITMAP *sprite, int x, int y, fixed angle, fixed scale);</code></pre><h2>DESCRIPTION</h2>
<p>Draws the sprite, similar to rotate_scaled_sprite_lit() except that it flips the sprite vertically first.</p>
 <h2>SEE ALSO</h2>
<p><b>rotate_sprite_lit</b>(3alleg4), <b>rotate_scaled_sprite_lit</b>(3alleg4), <b>rotate_sprite_v_flip_lit</b>(3alleg4)</p>
