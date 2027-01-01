---
title: "al_unmap_rgba(3)"
name: "al_unmap_rgba"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_unmap_rgba/"
description: "al_unmap_rgba – Allegro 5 API"
---

<p>al_unmap_rgba – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_unmap_rgba(ALLEGRO_COLOR color,
   unsigned char *r, unsigned char *g, unsigned char *b, unsigned char *a)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves components of an ALLEGRO_COLOR(3alleg5). Components will range from 0-255.</p>
<p>This function can be called before Allegro is initialized.</p> <h2>SEE ALSO</h2>
<p>al_unmap_rgb(3alleg5), al_unmap_rgba_f(3alleg5), al_unmap_rgb_f(3alleg5)</p>
