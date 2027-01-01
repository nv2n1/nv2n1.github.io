---
title: "al_get_bitmap_depth(3)"
name: "al_get_bitmap_depth"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_bitmap_depth/"
description: "al_get_bitmap_depth – Allegro 5 API"
---

<p>al_get_bitmap_depth – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_bitmap_depth(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the depthbuffer depth used by this bitmap if it is used with al_set_target_bitmap(3alleg5).</p> <h2>SINCE</h2>
<p>5.2.1</p> <p><i>[Unstable API]:</i> This is an experimental feature and currently only works for the OpenGL backend.</p>
