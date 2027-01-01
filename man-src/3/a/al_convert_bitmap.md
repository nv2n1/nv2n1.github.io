---
title: "al_convert_bitmap(3)"
name: "al_convert_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_convert_bitmap/"
description: "al_convert_bitmap – Allegro 5 API"
---

<p>al_convert_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_convert_bitmap(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Converts the bitmap to the current bitmap flags and format. The bitmap will be as if it was created anew with al_create_bitmap(3alleg5) but retain its contents. All of this bitmap’s sub-bitmaps are also converted. If the new bitmap type is memory, then the bitmap’s projection bitmap is reset to be orthographic.</p>
<p>If this bitmap is a sub-bitmap, then it, its parent and all the sibling sub-bitmaps are also converted.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_create_bitmap(3alleg5), al_set_new_bitmap_format(3alleg5), al_set_new_bitmap_flags(3alleg5), al_clone_bitmap(3alleg5)</p>
