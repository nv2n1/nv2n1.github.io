---
title: "al_lock_bitmap_blocked(3)"
name: "al_lock_bitmap_blocked"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_lock_bitmap_blocked/"
description: "al_lock_bitmap_blocked – Allegro 5 API"
---

<p>al_lock_bitmap_blocked – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_LOCKED_REGION *al_lock_bitmap_blocked(ALLEGRO_BITMAP *bitmap,
   int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_lock_bitmap(3alleg5), but allows locking bitmaps with a blocked pixel format (i.e. a format for which al_get_pixel_block_width(3alleg5) or al_get_pixel_block_height(3alleg5) do not return 1) in that format. To that end, this function also does not allow format conversion. For bitmap formats with a block size of 1, this function is identical to calling al_lock_bitmap(bmp, al_get_bitmap_format(bmp), flags).</p> <p><i>Note:</i> Currently there are no drawing functions that work when the bitmap is locked with a compressed format. al_get_pixel(3alleg5) will also not work.</p> <h2>SINCE</h2>
<p>5.1.9</p> <h2>SEE ALSO</h2>
<p>al_lock_bitmap(3alleg5), al_lock_bitmap_region_blocked(3alleg5)</p>
