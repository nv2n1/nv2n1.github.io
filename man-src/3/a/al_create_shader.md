---
title: "al_create_shader(3)"
name: "al_create_shader"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_shader/"
description: "al_create_shader – Allegro 5 API"
---

<p>al_create_shader – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_SHADER *al_create_shader(ALLEGRO_SHADER_PLATFORM platform)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a shader object.</p>
<p>The platform argument is one of the ALLEGRO_SHADER_PLATFORM(3alleg5) values, and specifies the type of shader object to create, and which language is used to program the shader.</p>
<p>The shader platform must be compatible with the type of display that you will use the shader with. For example, you cannot create and use a HLSL shader on an OpenGL display, nor a GLSL shader on a Direct3D display.</p>
<p>The ALLEGRO_SHADER_AUTO value automatically chooses the appropriate platform for the display currently targeted by the calling thread; there must be such a display. It will create a GLSL shader for an OpenGL display, and a HLSL shader for a Direct3D display.</p>
<p>Returns the shader object on success. Otherwise, returns NULL.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_attach_shader_source(3alleg5), al_attach_shader_source_file(3alleg5), al_build_shader(3alleg5), al_use_shader(3alleg5), al_destroy_shader(3alleg5), al_get_shader_platform(3alleg5)</p>
