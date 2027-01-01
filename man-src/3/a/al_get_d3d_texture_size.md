---
title: "al_get_d3d_texture_size(3)"
name: "al_get_d3d_texture_size"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_d3d_texture_size/"
description: "al_get_d3d_texture_size – Allegro 5 API"
---

<p>al_get_d3d_texture_size – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_direct3d.h&gt;
bool al_get_d3d_texture_size(ALLEGRO_BITMAP *bitmap, int *width, int *height)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves the size of the Direct3D texture used for the bitmap.</p>
<p>Returns true on success, false on failure. Zero width and height are returned if the bitmap is not a Direct3D bitmap.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_get_d3d_texture_position(3alleg5)</p>
