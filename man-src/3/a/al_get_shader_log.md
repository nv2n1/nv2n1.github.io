---
title: "al_get_shader_log(3)"
name: "al_get_shader_log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_shader_log/"
description: "al_get_shader_log – Allegro 5 API"
---

<p>al_get_shader_log – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_get_shader_log(ALLEGRO_SHADER *shader)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return a read-only string containing the information log for a shader program. The log is updated by certain functions, such as al_attach_shader_source(3alleg5) or al_build_shader(3alleg5) when there is an error.</p>
<p>This function never returns NULL.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_attach_shader_source(3alleg5), al_attach_shader_source_file(3alleg5), al_build_shader(3alleg5)</p>
