---

title: "masked_stretch_blit(3)"
name: "masked_stretch_blit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-masked_stretch_blit/"
description: "masked_stretch_blit – Scales a rectangular area skipping pixels with the mask color. Allegro game programming library."
---

<p>masked_stretch_blit – Scales a rectangular area skipping pixels with the mask color. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void masked_stretch_blit(BITMAP *source, BITMAP *dest, int source_x, source_y, source_w, source_h, int dest_x, dest_y, dest_w, dest_h);</code></pre><h2>DESCRIPTION</h2>
<p>Like masked_blit(), except it can scale images (so the source and destination rectangles don't need to be the same size). This routine doesn't do as much safety checking as the regular masked_blit(): in particular you must take care not to copy from areas outside the source bitmap. Moreover, the source must be a memory bitmap. Example:</p>

<pre>   BITMAP *hud_overlay;
   ...
   /* Stretch hud overlay over the screen. */
   masked_stretch_blit(hud_overlay, screen, 0, 0,
                       hud_overlay-&gt;w, hud_overlay-&gt;h,
                       0, 0, SCREEN_W, SCREEN_H);</pre>
 <h2>SEE ALSO</h2>
<p><b>blit</b>(3alleg4), <b>masked_blit</b>(3alleg4), <b>stretch_blit</b>(3alleg4), <b>stretch_sprite</b>(3alleg4)</p>
