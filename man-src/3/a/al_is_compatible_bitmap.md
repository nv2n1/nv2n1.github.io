---
title: "al_is_compatible_bitmap(3)"
name: "al_is_compatible_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_is_compatible_bitmap/"
description: "al_is_compatible_bitmap – Allegro 5 API"
---

<p>al_is_compatible_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_is_compatible_bitmap(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>D3D and OpenGL allow sharing a texture in a way so it can be used for multiple windows. Each ALLEGRO_BITMAP(3alleg5) created with al_create_bitmap(3alleg5) however is usually tied to a single ALLEGRO_DISPLAY. This function can be used to know if the bitmap is compatible with the given display, even if it is a different display to the one it was created with. It returns true if the bitmap is compatible (things like a cached texture version can be used) and false otherwise (blitting in the current display will be slow).</p>
<p>The only time this function is useful is if you are using multiple windows and need accelerated blitting of the same bitmaps to both.</p>
<p>Returns true if the bitmap is compatible with the current display, false otherwise. If there is no current display, false is returned.</p>
