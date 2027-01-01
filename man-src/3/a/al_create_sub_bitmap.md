---
title: "al_create_sub_bitmap(3)"
name: "al_create_sub_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_sub_bitmap/"
description: "al_create_sub_bitmap – Allegro 5 API"
---

<p>al_create_sub_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_BITMAP *al_create_sub_bitmap(ALLEGRO_BITMAP *parent,
   int x, int y, int w, int h)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a sub-bitmap of the parent, at the specified coordinates and of the specified size. A sub-bitmap is a bitmap that shares drawing memory with a pre-existing (parent) bitmap, but possibly with a different size and clipping settings.</p>
<p>The sub-bitmap may originate off or extend past the parent bitmap.</p>
<p>See the discussion in al_get_backbuffer(3alleg5) about using sub-bitmaps of the backbuffer.</p>
<p>The parent bitmap’s clipping rectangles are ignored.</p>
<p>If a sub-bitmap was not or cannot be created then NULL is returned.</p>
<p>When you are done with using the sub-bitmap you must call al_destroy_bitmap(3alleg5) on it to free any resources allocated for it.</p>
<p>Note that destroying parents of sub-bitmaps will not destroy the sub-bitmaps; instead the sub-bitmaps become invalid and should no longer be used for drawing - they still must be destroyed with al_destroy_bitmap(3alleg5) however. It does not matter whether you destroy a sub-bitmap before or after its parent otherwise.</p> <h2>SEE ALSO</h2>
<p>al_create_bitmap(3alleg5)</p>
