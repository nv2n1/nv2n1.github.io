---
title: "al_build_shader(3)"
name: "al_build_shader"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_build_shader/"
description: "al_build_shader – Allegro 5 API"
---

<p>al_build_shader – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_build_shader(ALLEGRO_SHADER *shader)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This is required before the shader can be used with al_use_shader(3alleg5). It should be called after successfully attaching the pixel and/or vertex shaders with al_attach_shader_source(3alleg5) or al_attach_shader_source_file(3alleg5).</p>
<p>Returns true on success and false on error, in which case the error log is updated. The error log can be retrieved with al_get_shader_log(3alleg5).</p> <p><i>Note:</i> If you are using the ALLEGRO_PROGRAMMABLE_PIPELINE flag, then you must specify both a pixel and a vertex shader sources for anything to be rendered.</p> <h2>SINCE</h2>
<p>5.1.6</p> <h2>SEE ALSO</h2>
<p>al_use_shader(3alleg5), al_get_shader_log(3alleg5)</p>
