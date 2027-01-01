---
title: "al_get_opengl_texture(3)"
name: "al_get_opengl_texture"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_opengl_texture/"
description: "al_get_opengl_texture – Allegro 5 API"
---

<p>al_get_opengl_texture – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
GLuint al_get_opengl_texture(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the OpenGL texture id internally used by the given bitmap if it uses one, else 0.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>bitmap = al_load_bitmap(&quot;my_texture.png&quot;);
texture = al_get_opengl_texture(bitmap);
if (texture != 0)
    glBindTexture(GL_TEXTURE_2D, texture);
    </pre> </dd>
</dl>
