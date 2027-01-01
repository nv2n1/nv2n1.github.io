---
title: "al_get_d3d_system_texture(3)"
name: "al_get_d3d_system_texture"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_d3d_system_texture/"
description: "al_get_d3d_system_texture – Allegro 5 API"
---

<p>al_get_d3d_system_texture – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_direct3d.h&gt;
LPDIRECT3DTEXTURE9 al_get_d3d_system_texture(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the system texture (stored with the D3DPOOL_SYSTEMMEM flags). This texture is used for the render-to-texture feature set.</p>
<p><i>Returns:</i> A pointer to the Direct3D system texture.</p>
