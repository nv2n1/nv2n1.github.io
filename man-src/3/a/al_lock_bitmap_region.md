---
title: "al_lock_bitmap_region(3)"
name: "al_lock_bitmap_region"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_lock_bitmap_region/"
description: "al_lock_bitmap_region – Allegro 5 API"
---

<p>al_lock_bitmap_region – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_LOCKED_REGION *al_lock_bitmap_region(ALLEGRO_BITMAP *bitmap,
   int x, int y, int width, int height, int format, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_lock_bitmap(3alleg5), but only locks a specific area of the bitmap. If the bitmap is a video bitmap, only that area of the texture will be updated when it is unlocked. Locking only the region you indend to modify will be faster than locking the whole bitmap.</p> <p><i>Note:</i> Using the ALLEGRO_LOCK_WRITEONLY with a blocked pixel format (i.e. formats for which al_get_pixel_block_width(3alleg5) or al_get_pixel_block_height(3alleg5) do not return 1) requires you to have the region be aligned to the block width for optimal performance. If it is not, then the function will have to lock the region with the ALLEGRO_LOCK_READWRITE instead in order to pad this region with valid data.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_LOCKED_REGION(3alleg5), ALLEGRO_PIXEL_FORMAT(3alleg5), al_unlock_bitmap(3alleg5)</p>
