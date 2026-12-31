---
title: "mask_color_16(3)"
name: "mask_color_16"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mask_color_16/"
description: "MASK_COLOR_8, MASK_COLOR_15, MASK_COLOR_16, MASK_COLOR_24, MASK_COLOR_32 – Constant representing the mask value in sprites. Allegro game programming library."
---

<p>MASK_COLOR_8, MASK_COLOR_15, MASK_COLOR_16, MASK_COLOR_24, MASK_COLOR_32 – Constant representing the mask value in sprites. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define MASK_COLOR_8 0
#define MASK_COLOR_15 (5.5.5 pink)
#define MASK_COLOR_16 (5.6.5 pink)
#define MASK_COLOR_24 (8.8.8 pink)
#define MASK_COLOR_32 (8.8.8 pink)</code></pre><h2>DESCRIPTION</h2>
<p>Constants representing the colors used to mask transparent sprite pixels for each color depth. In 256-color resolutions this is zero, and in truecolor modes it is bright pink (maximum red and blue, zero green).</p>

 <h2>SEE ALSO</h2>
<p><b>bitmap_mask_color</b>(3alleg4), <b>makecol</b>(3alleg4), <b>draw_sprite</b>(3alleg4), <b>masked_blit</b>(3alleg4)</p>
