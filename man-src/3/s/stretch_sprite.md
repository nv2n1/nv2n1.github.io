---
title: "stretch_sprite(3)"
name: "stretch_sprite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stretch_sprite/"
description: "stretch_sprite – Stretches a sprite to the destination bitmap. Allegro game programming library."
---

<p>stretch_sprite – Stretches a sprite to the destination bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void stretch_sprite(BITMAP *bmp, BITMAP *sprite, int x, int y, int w, int h);</code></pre><h2>DESCRIPTION</h2>
<p>Like draw_sprite(), except it can stretch the sprite image to the specified width and height and requires the sprite image and destination bitmap to be of the same color depth. Moreover, the sprite image must be a memory bitmap. Example:</p>

<pre>   /* Create tunnel like effect. */
   for (step = 1; step 
      int width = SCREEN_W / step;
      int height = SCREEN_H / step;
      stretch_sprite(screen, image, SCREEN_W / 2 - width / 2,
                     SCREEN_H / 2 - height / 2, width, height);
   }</pre>
 <h2>SEE ALSO</h2>
<p><b>draw_sprite</b>(3alleg4), <b>stretch_blit</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4)</p>
