---
title: "pivot_sprite_trans(3)"
name: "pivot_sprite_trans"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pivot_sprite_trans/"
description: "pivot_sprite_trans – Rotates a sprite around a specified point. Allegro game programming library."
---

<p>pivot_sprite_trans – Rotates a sprite around a specified point. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void pivot_sprite_trans(BITMAP *bmp, BITMAP *sprite, int x, int y, int cx, int cy, fixed angle);</code></pre><h2>DESCRIPTION</h2>
<p>Like rotate_sprite_trans(), but aligns the point in the sprite given by (cx, cy) to (x, y) in the bitmap, then rotates around this point.</p>
 <h2>SEE ALSO</h2>
<p><b>rotate_sprite_trans</b>(3alleg4), <b>pivot_scaled_sprite_trans</b>(3alleg4), <b>pivot_sprite_v_flip_trans</b>(3alleg4), <b>exsprite</b>(3alleg4)</p>
