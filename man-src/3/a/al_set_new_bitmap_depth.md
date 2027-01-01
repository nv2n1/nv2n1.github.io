---
title: "al_set_new_bitmap_depth(3)"
name: "al_set_new_bitmap_depth"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_bitmap_depth/"
description: "al_set_new_bitmap_depth – Allegro 5 API"
---

<p>al_set_new_bitmap_depth – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_bitmap_depth(int depth)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the depthbuffer depth used by newly created bitmaps (on the current thread) if they are used with al_set_target_bitmap(3alleg5). 0 means no depth-buffer will be created when drawing into the bitmap, which is the default.</p> <h2>SINCE</h2>
<p>5.2.1</p> <p><i>[Unstable API]:</i> This is an experimental feature and currently only works for the OpenGL backend.</p>
