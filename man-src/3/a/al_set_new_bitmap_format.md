---
title: "al_set_new_bitmap_format(3)"
name: "al_set_new_bitmap_format"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_bitmap_format/"
description: "al_set_new_bitmap_format – Allegro 5 API"
---

<p>al_set_new_bitmap_format – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_bitmap_format(int format)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the pixel format (ALLEGRO_PIXEL_FORMAT(3alleg5)) for newly created bitmaps. The default format is 0 and means the display driver will choose the best format.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_PIXEL_FORMAT(3alleg5), al_get_new_bitmap_format(3alleg5), al_get_bitmap_format(3alleg5)</p>
