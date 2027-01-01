---
title: "al_get_opengl_texture_size(3)"
name: "al_get_opengl_texture_size"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_opengl_texture_size/"
description: "al_get_opengl_texture_size – Allegro 5 API"
---

<p>al_get_opengl_texture_size – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
bool al_get_opengl_texture_size(ALLEGRO_BITMAP *bitmap, int *w, int *h)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves the size of the texture used for the bitmap. This can be different from the bitmap size if OpenGL only supports power-of-two sizes or if it is a sub-bitmap.</p>
<p>Returns true on success, false on failure. Zero width and height are returned if the bitmap is not an OpenGL bitmap.</p> <h2>SEE ALSO</h2>
<p>al_get_opengl_texture_position(3alleg5)</p>
