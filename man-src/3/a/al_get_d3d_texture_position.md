---
title: "al_get_d3d_texture_position(3)"
name: "al_get_d3d_texture_position"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_d3d_texture_position/"
description: "al_get_d3d_texture_position – Allegro 5 API"
---

<p>al_get_d3d_texture_position – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_direct3d.h&gt;
void al_get_d3d_texture_position(ALLEGRO_BITMAP *bitmap, int *u, int *v)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the u/v coordinates for the top/left corner of the bitmap within the used texture, in pixels.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>bitmap - ALLEGRO_BITMAP to examine</dd> 
<dt>•</dt> 
<dd>u - Will hold the returned u coordinate</dd> 
<dt>•</dt> 
<dd>v - Will hold the returned v coordinate</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_get_d3d_texture_size(3alleg5)</p>
