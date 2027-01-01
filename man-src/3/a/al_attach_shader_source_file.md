---
title: "al_attach_shader_source_file(3)"
name: "al_attach_shader_source_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_attach_shader_source_file/"
description: "al_attach_shader_source_file – Allegro 5 API"
---

<p>al_attach_shader_source_file – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_attach_shader_source_file(ALLEGRO_SHADER *shader,
   ALLEGRO_SHADER_TYPE type, const char *filename)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_attach_shader_source(3alleg5) but reads the source code for the shader from the named file.</p>
<p>Returns true on success and false on error, in which case the error log is updated. The error log can be retrieved with al_get_shader_log(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_attach_shader_source(3alleg5), al_build_shader(3alleg5), al_get_shader_log(3alleg5)</p>
