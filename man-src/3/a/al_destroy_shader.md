---
title: "al_destroy_shader(3)"
name: "al_destroy_shader"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_shader/"
description: "al_destroy_shader – Allegro 5 API"
---

<p>al_destroy_shader – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_shader(ALLEGRO_SHADER *shader)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroy a shader. Any bitmaps which currently use the shader will implicitly stop using the shader. In multi-threaded programs, be careful that no such bitmaps are being accessed by other threads at the time.</p>
<p>As a convenience, if the target bitmap of the calling thread is using the shader then the shader is implicitly unused before being destroyed.</p>
<p>This function does nothing if the shader argument is NULL.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_create_shader(3alleg5)</p>
