---
title: "al_unlock_bitmap(3)"
name: "al_unlock_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_unlock_bitmap/"
description: "al_unlock_bitmap – Allegro 5 API"
---

<p>al_unlock_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_unlock_bitmap(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Unlock a previously locked bitmap or bitmap region. If the bitmap is a video bitmap, the texture will be updated to match the system memory copy (unless it was locked read only).</p> <h2>SEE ALSO</h2>
<p>al_lock_bitmap(3alleg5), al_lock_bitmap_region(3alleg5), al_lock_bitmap_blocked(3alleg5), al_lock_bitmap_region_blocked(3alleg5)</p>
