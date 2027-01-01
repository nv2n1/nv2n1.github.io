---
title: "al_set_shader_matrix(3)"
name: "al_set_shader_matrix"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_shader_matrix/"
description: "al_set_shader_matrix – Allegro 5 API"
---

<p>al_set_shader_matrix – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_shader_matrix(const char *name,
   const ALLEGRO_TRANSFORM *matrix)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets a matrix uniform of the current target bitmap’s shader.</p>
<p>Returns true on success. Otherwise returns false, e.g. if the uniform by that name does not exist in the shader.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_use_shader(3alleg5)</p>
