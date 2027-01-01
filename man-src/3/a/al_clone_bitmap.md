---
title: "al_clone_bitmap(3)"
name: "al_clone_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_clone_bitmap/"
description: "al_clone_bitmap – Allegro 5 API"
---

<p>al_clone_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_BITMAP *al_clone_bitmap(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a new bitmap with al_create_bitmap(3alleg5), and copy the pixel data from the old bitmap across. The newly created bitmap will be created with the current new bitmap flags, and not the ones that were used to create the original bitmap. If the new bitmap is a memory bitmap, its projection bitmap is reset to be orthographic.</p> <h2>SEE ALSO</h2>
<p>al_create_bitmap(3alleg5), al_set_new_bitmap_format(3alleg5), al_set_new_bitmap_flags(3alleg5), al_convert_bitmap(3alleg5)</p>
