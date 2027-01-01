---
title: "al_use_shader(3)"
name: "al_use_shader"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_use_shader/"
description: "al_use_shader – Allegro 5 API"
---

<p>al_use_shader – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_use_shader(ALLEGRO_SHADER *shader)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Uses the shader for subsequent drawing operations on the current target bitmap. Pass NULL to stop using any shader on the current target bitmap.</p>
<p>Returns true on success. Otherwise returns false, e.g. because the shader is incompatible with the target bitmap.</p> <h2>SINCE</h2>
<p>5.1.6</p> <h2>SEE ALSO</h2>
<p>al_destroy_shader(3alleg5), al_set_shader_sampler(3alleg5), al_set_shader_matrix(3alleg5), al_set_shader_int(3alleg5), al_set_shader_float(3alleg5), al_set_shader_bool(3alleg5), al_set_shader_int_vector(3alleg5), al_set_shader_float_vector(3alleg5), al_get_current_shader(3alleg5)</p>
