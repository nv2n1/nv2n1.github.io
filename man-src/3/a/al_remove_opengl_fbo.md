---
title: "al_remove_opengl_fbo(3)"
name: "al_remove_opengl_fbo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_remove_opengl_fbo/"
description: "al_remove_opengl_fbo – Allegro 5 API"
---

<p>al_remove_opengl_fbo – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
void al_remove_opengl_fbo(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Explicitly free an OpenGL FBO created for a bitmap, if it has one. Usually you do not need to worry about freeing FBOs, unless you use al_get_opengl_fbo(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_get_opengl_fbo(3alleg5), al_set_target_bitmap(3alleg5)</p>
