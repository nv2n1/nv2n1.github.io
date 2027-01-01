---
title: "al_convert_mask_to_alpha(3)"
name: "al_convert_mask_to_alpha"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_convert_mask_to_alpha/"
description: "al_convert_mask_to_alpha – Allegro 5 API"
---

<p>al_convert_mask_to_alpha – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_convert_mask_to_alpha(ALLEGRO_BITMAP *bitmap, ALLEGRO_COLOR mask_color)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Convert the given mask color to an alpha channel in the bitmap. Can be used to convert older 4.2-style bitmaps with magic pink to alpha-ready bitmaps.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_COLOR(3alleg5)</p>
