---
title: "al_set_shader_bool(3)"
name: "al_set_shader_bool"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_shader_bool/"
description: "al_set_shader_bool – Allegro 5 API"
---

<p>al_set_shader_bool – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_shader_bool(const char *name, bool b)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets a boolean uniform of the target bitmap’s shader.</p>
<p>Returns true on success. Otherwise returns false, e.g. if the uniform by that name does not exist in the shader.</p> <h2>SINCE</h2>
<p>5.1.6</p> <h2>SEE ALSO</h2>
<p>al_use_shader(3alleg5)</p>
