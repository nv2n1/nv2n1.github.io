---
title: "al_get_opengl_fbo(3)"
name: "al_get_opengl_fbo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_opengl_fbo/"
description: "al_get_opengl_fbo – Allegro 5 API"
---

<p>al_get_opengl_fbo – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
GLuint al_get_opengl_fbo(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the OpenGL FBO id internally used by the given bitmap if it uses one, otherwise returns zero. No attempt will be made to create an FBO if the bitmap is not owned by the current display.</p>
<p>The FBO returned by this function will only be freed when the bitmap is destroyed, or if you call al_remove_opengl_fbo(3alleg5) on the bitmap.</p> <p><i>Note:</i> In Allegro 5.0.0 this function only returned an FBO which had previously been created by calling al_set_target_bitmap(3alleg5). It would not attempt to create an FBO itself. This has since been changed.</p> <h2>SEE ALSO</h2>
<p>al_remove_opengl_fbo(3alleg5), al_set_target_bitmap(3alleg5)</p>
