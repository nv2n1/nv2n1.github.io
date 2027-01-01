---
title: "al_get_pixel(3)"
name: "al_get_pixel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_pixel/"
description: "al_get_pixel – Allegro 5 API"
---

<p>al_get_pixel – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_COLOR al_get_pixel(ALLEGRO_BITMAP *bitmap, int x, int y)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get a pixel’s color value from the specified bitmap. This operation is slow on non-memory bitmaps. Consider locking the bitmap if you are going to use this function multiple times on the same bitmap.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_COLOR(3alleg5), al_put_pixel(3alleg5), al_lock_bitmap(3alleg5)</p>
