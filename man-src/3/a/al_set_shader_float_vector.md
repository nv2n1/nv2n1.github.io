---
title: "al_set_shader_float_vector(3)"
name: "al_set_shader_float_vector"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_shader_float_vector/"
description: "al_set_shader_float_vector – Allegro 5 API"
---

<p>al_set_shader_float_vector – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_shader_float_vector(const char *name,
   int num_components, const float *f, int num_elems)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Same as al_set_shader_int_vector(3alleg5) except all values are float instead of int.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_set_shader_int_vector(3alleg5), al_use_shader(3alleg5)</p>
