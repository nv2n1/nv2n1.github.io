---
title: "al_get_opengl_version(3)"
name: "al_get_opengl_version"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_opengl_version/"
description: "al_get_opengl_version – Allegro 5 API"
---

<p>al_get_opengl_version – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
uint32_t al_get_opengl_version(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the OpenGL or OpenGL ES version number of the client (the computer the program is running on), for the current display. “1.0” is returned as 0x01000000, “1.2.1” is returned as 0x01020100, and “1.2.2” as 0x01020200, etc.</p>
<p>A valid OpenGL context must exist for this function to work, which means you may <i>not</i> call it before al_create_display(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_get_opengl_variant(3alleg5)</p>
