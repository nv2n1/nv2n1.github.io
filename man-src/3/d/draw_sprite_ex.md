---
title: "draw_sprite_ex(3)"
name: "draw_sprite_ex"
section: "3"
letter: "d"
url: "/docs/linux/man/3-draw_sprite_ex/"
description: "draw_sprite_ex – Draws a optionally flipped/blended/tinted sprite on the bitmap. Allegro game programming library."
---

<p>draw_sprite_ex – Draws a optionally flipped/blended/tinted sprite on the bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void draw_sprite_ex(BITMAP *bmp, BITMAP *sprite, int x, int y, int mode, int flip);</code></pre><h2>DESCRIPTION</h2>
<p>Draws the sprite image onto the destination bitmap using the specified mode argument, optionally flipping the sprite in the orientation specified by flip argument. The mode argument defines how is sprite going to be drawn on the destination bitmap:</p>

<pre>   DRAW_SPRITE_NORMAL     - draws a masked sprite, like draw_sprite()
   DRAW_SPRITE_LIT        - draws a tinted sprite, like draw_lit_sprite()
   DRAW_SPRITE_TRANS      - draws a blended sprite, like draw_trans_sprite()
   </pre>
<p>The flip argument defines the flipping orientation:</p>

<pre>   DRAW_SPRITE_NO_FLIP = 0    - do not perform flipping
   DRAW_SPRITE_H_FLIP         - flip horizontally
   DRAW_SPRITE_V_FLIP         - flip vertically
   DRAW_SPRITE_VH_FLIP        - flip both vertically and horizontally
   </pre>
 <h2>SEE ALSO</h2>
<p><b>draw_sprite</b>(3alleg4), <b>draw_sprite_v_flip</b>(3alleg4), <b>draw_sprite_h_flip</b>(3alleg4), <b>draw_trans_sprite</b>(3alleg4), <b>draw_lit_sprite</b>(3alleg4), <b>extrans2</b>(3alleg4)</p>
