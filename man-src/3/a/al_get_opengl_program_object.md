---
title: "al_get_opengl_program_object(3)"
name: "al_get_opengl_program_object"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_opengl_program_object/"
description: "al_get_opengl_program_object – Allegro 5 API"
---

<p>al_get_opengl_program_object – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
GLuint al_get_opengl_program_object(ALLEGRO_SHADER *shader)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the OpenGL program object associated with this shader, if the platform is ALLEGRO_SHADER_GLSL. Otherwise, returns 0.</p>
