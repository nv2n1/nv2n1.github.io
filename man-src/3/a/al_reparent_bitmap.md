---
title: "al_reparent_bitmap(3)"
name: "al_reparent_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_reparent_bitmap/"
description: "al_reparent_bitmap – Allegro 5 API"
---

<p>al_reparent_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_reparent_bitmap(ALLEGRO_BITMAP *bitmap, ALLEGRO_BITMAP *parent,
   int x, int y, int w, int h)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>For a sub-bitmap, changes the parent, position and size. This is the same as destroying the bitmap and re-creating it with al_create_sub_bitmap(3alleg5) - except the bitmap pointer stays the same. This has many uses, for example an animation player could return a single bitmap which can just be re-parented to different animation frames without having to re-draw the contents. Or a sprite atlas could re-arrange its sprites without having to invalidate all existing bitmaps.</p> <h2>SEE ALSO</h2>
<p>al_create_sub_bitmap(3alleg5), al_get_parent_bitmap(3alleg5)</p> <h2>SINCE</h2>
<p>5.1.12</p>
