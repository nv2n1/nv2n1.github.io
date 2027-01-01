---
title: "al_get_parent_bitmap(3)"
name: "al_get_parent_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_parent_bitmap/"
description: "al_get_parent_bitmap – Allegro 5 API"
---

<p>al_get_parent_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_BITMAP *al_get_parent_bitmap(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the bitmap this bitmap is a sub-bitmap of. Returns NULL if this bitmap is not a sub-bitmap. This function always returns the real bitmap, and never a sub-bitmap. This might NOT match what was passed to al_create_sub_bitmap(3alleg5). Consider this code, for instance:</p>
<dl> 
 
<dd> <pre>ALLEGRO_BITMAP* a = al_create_bitmap(512, 512);
ALLEGRO_BITMAP* b = al_create_sub_bitmap(a, 128, 128, 256, 256);
ALLEGRO_BITMAP* c = al_create_sub_bitmap(b, 64, 64, 128, 128);
ASSERT(al_get_parent_bitmap(b) == a &amp;&amp; al_get_parent_bitmap(c) == a);
    </pre> </dd>
</dl>
<p>The assertion will pass because only a is a real bitmap, and both b and c are its sub-bitmaps.</p> <h2>SINCE</h2>
<p>5.0.6, 5.1.2</p> <h2>SEE ALSO</h2>
<p>al_create_sub_bitmap(3alleg5), al_is_sub_bitmap(3alleg5)</p>
