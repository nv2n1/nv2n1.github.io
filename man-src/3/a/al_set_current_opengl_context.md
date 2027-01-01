---
title: "al_set_current_opengl_context(3)"
name: "al_set_current_opengl_context"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_current_opengl_context/"
description: "al_set_current_opengl_context – Allegro 5 API"
---

<p>al_set_current_opengl_context – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
void al_set_current_opengl_context(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Make the OpenGL context associated with the given display current for the calling thread. If there is a current target bitmap which belongs to a different OpenGL context, the target bitmap will be changed to NULL.</p>
<p>Normally you do not need to use this function, as the context will be made current when you call al_set_target_bitmap(3alleg5) or al_set_target_backbuffer(3alleg5). You might need it if you created an OpenGL “forward compatible” context. Then al_get_backbuffer(3alleg5) only returns NULL, so it would not work to pass that to al_set_target_bitmap(3alleg5).</p>
