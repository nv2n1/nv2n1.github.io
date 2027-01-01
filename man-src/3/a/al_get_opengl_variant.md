---
title: "al_get_opengl_variant(3)"
name: "al_get_opengl_variant"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_opengl_variant/"
description: "al_get_opengl_variant – Allegro 5 API"
---

<p>al_get_opengl_variant – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_opengl.h&gt;
int al_get_opengl_variant(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the variant or type of OpenGL used on the running platform. This function can be called before creating a display or setting properties for new displays. Possible values are:</p>
<dl> 
<dt>ALLEGRO_DESKTOP_OPENGL</dt> 
<dd>Regular OpenGL as seen on desktop/laptop computers.</dd> 
<dt>ALLEGRO_OPENGL_ES</dt> 
<dd>Trimmed down version of OpenGL used on many small consumer electronic devices such as handheld (and sometimes full size) consoles.</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_get_opengl_version(3alleg5)</p>
