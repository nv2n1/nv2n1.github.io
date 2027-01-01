---
title: "al_lock_bitmap_region_blocked(3)"
name: "al_lock_bitmap_region_blocked"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_lock_bitmap_region_blocked/"
description: "al_lock_bitmap_region_blocked – Allegro 5 API"
---

<p>al_lock_bitmap_region_blocked – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_LOCKED_REGION *al_lock_bitmap_region_blocked(ALLEGRO_BITMAP *bitmap,
   int x_block, int y_block, int width_block, int height_block, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_lock_bitmap_blocked(3alleg5), but allows locking a sub-region, for performance. Unlike al_lock_bitmap_region(3alleg5) the region specified in terms of blocks and not pixels.</p> <h2>SINCE</h2>
<p>5.1.9</p> <h2>SEE ALSO</h2>
<p>al_lock_bitmap_region(3alleg5), al_lock_bitmap_blocked(3alleg5)</p>
