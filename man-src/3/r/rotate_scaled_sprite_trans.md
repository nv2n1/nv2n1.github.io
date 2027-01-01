---
title: "rotate_scaled_sprite_trans(3)"
name: "rotate_scaled_sprite_trans"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rotate_scaled_sprite_trans/"
description: "rotate_scaled_sprite_trans – Rotates and stretches a sprite. Allegro game programming library."
---

<p>rotate_scaled_sprite_trans – Rotates and stretches a sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void rotate_scaled_sprite_trans(BITMAP *bmp, BITMAP *sprite, int x, int y, fixed angle, fixed scale);</code></pre><h2>DESCRIPTION</h2>
<p>Like rotate_sprite_trans(), but stretches or shrinks the image at the same time as rotating it.</p>
 <h2>SEE ALSO</h2>
<p><b>rotate_sprite_trans</b>(3alleg4), <b>rotate_scaled_sprite_v_flip_trans</b>(3alleg4), <b>pivot_scaled_sprite_trans</b>(3alleg4), <b>pivot_scaled_sprite_v_flip_trans</b>(3alleg4), <b>exrotscl</b>(3alleg4)</p>
