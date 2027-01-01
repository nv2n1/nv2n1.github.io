---
title: "rotate_sprite_trans(3)"
name: "rotate_sprite_trans"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rotate_sprite_trans/"
description: "rotate_sprite_trans – Rotates a sprite. Allegro game programming library."
---

<p>rotate_sprite_trans – Rotates a sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>void rotate_sprite_trans(BITMAP *bmp, BITMAP *sprite,</p><pre><code>int x, int y, fixed angle);</code></pre><h2>DESCRIPTION</h2>
<p>Draws the sprite image onto the bitmap. It is placed with its top left corner at the specified position, then rotated by the specified angle around its centre. The angle is a fixed point 16.16 number in the same format used by the fixed point trig routines, with 256 equal to a full circle, 64 a right angle, etc. All rotation functions can draw between any two bitmaps, even screen bitmaps or bitmaps of different color depth.</p>
<p>Positive increments of the angle will make the sprite rotate clockwise on the screen, as demonstrated by the Allegro example.</p>
 <h2>SEE ALSO</h2>
<p><b>draw_trans_sprite</b>(3alleg4), <b>rotate_scaled_sprite_trans</b>(3alleg4), <b>rotate_sprite_v_flip_trans</b>(3alleg4), <b>rotate_scaled_sprite_v_flip_trans</b>(3alleg4), <b>pivot_sprite_trans</b>(3alleg4), <b>pivot_sprite_v_flip_trans</b>(3alleg4), <b>pivot_scaled_sprite_trans</b>(3alleg4), <b>pivot_scaled_sprite_v_flip_trans</b>(3alleg4), <b>itofix</b>(3alleg4), <b>exsprite</b>(3alleg4)</p>
