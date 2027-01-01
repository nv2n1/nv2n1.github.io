---
title: "al_set_shader_int_vector(3)"
name: "al_set_shader_int_vector"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_shader_int_vector/"
description: "al_set_shader_int_vector – Allegro 5 API"
---

<p>al_set_shader_int_vector – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_shader_int_vector(const char *name,
   int num_components, const int *i, int num_elems)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets an integer vector array uniform of the current target bitmap’s shader. The `num_components' parameter can take one of the values 1, 2, 3 or 4. If it is 1 then an array of `num_elems' integer elements is added. Otherwise each added array element is assumed to be a vector with 2, 3 or 4 components in it.</p>
<p>For example, if you have a GLSL uniform declared as uniform ivec3 flowers[4] or an HLSL uniform declared as uniform int3 flowers[4], then you’d use this function from your code like so:</p>
<dl> 
 
<dd> <pre>int flowers[4][3] =
{
   {1, 2, 3},
   {4, 5, 6},
   {7, 8, 9},
   {2, 5, 7}
};
al_set_shader_int_vector(&quot;flowers&quot;, 3, (int*)flowers, 4);
    </pre> </dd>
</dl>
<p>Returns true on success. Otherwise returns false, e.g. if the uniform by that name does not exist in the shader.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_set_shader_float_vector(3alleg5), al_use_shader(3alleg5)</p>
