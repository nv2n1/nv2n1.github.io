---
title: "rotate_sprite_v_flip_lit(3)"
name: "rotate_sprite_v_flip_lit"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rotate_sprite_v_flip_lit/"
description: "rotate_sprite_v_flip_lit – Rotates and flips a sprite. Allegro game programming library."
---

<p>rotate_sprite_v_flip_lit – Rotates and flips a sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void rotate_sprite_v_flip_lit(BITMAP *bmp, BITMAP *sprite, int x, int y, fixed angle);</code></pre><h2>DESCRIPTION</h2>
<p>Like rotate_sprite_lit, but flips the image vertically before rotating it. To flip horizontally, use this routine but add itofix(128) to the angle. To flip in both directions, use rotate_sprite() and add itofix(128) to its angle.</p>
 <h2>SEE ALSO</h2>
<p><b>rotate_sprite_lit</b>(3alleg4), <b>rotate_scaled_sprite_v_flip_lit</b>(3alleg4), <b>pivot_sprite_v_flip_lit</b>(3alleg4), <b>pivot_scaled_sprite_v_flip_lit</b>(3alleg4), <b>exsprite</b>(3alleg4)</p>
