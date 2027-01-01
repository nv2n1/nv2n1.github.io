---
title: "al_get_default_shader_source(3)"
name: "al_get_default_shader_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_default_shader_source/"
description: "al_get_default_shader_source – Allegro 5 API"
---

<p>al_get_default_shader_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char const *al_get_default_shader_source(ALLEGRO_SHADER_PLATFORM platform,
   ALLEGRO_SHADER_TYPE type)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns a string containing the source code to Allegro’s default vertex or pixel shader appropriate for the passed platform. The ALLEGRO_SHADER_AUTO value means GLSL is used if OpenGL is being used otherwise HLSL. ALLEGRO_SHADER_AUTO requires that there is a current display set on the calling thread. This function can return NULL if Allegro was built without support for shaders of the selected platform.</p> <h2>SINCE</h2>
<p>5.1.6</p> <h2>SEE ALSO</h2>
<p>al_attach_shader_source(3alleg5)</p>
