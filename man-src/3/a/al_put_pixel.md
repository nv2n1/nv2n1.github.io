---
title: "al_put_pixel(3)"
name: "al_put_pixel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_put_pixel/"
description: "al_put_pixel – Allegro 5 API"
---

<p>al_put_pixel – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_put_pixel(int x, int y, ALLEGRO_COLOR color)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draw a single pixel on the target bitmap. This operation is slow on non-memory bitmaps. Consider locking the bitmap if you are going to use this function multiple times on the same bitmap. This function is not affected by the transformations or the color blenders.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_COLOR(3alleg5), al_get_pixel(3alleg5), al_put_blended_pixel(3alleg5), al_lock_bitmap(3alleg5)</p>
