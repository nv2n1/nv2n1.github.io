---
title: "al_unmap_rgba_f(3)"
name: "al_unmap_rgba_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_unmap_rgba_f/"
description: "al_unmap_rgba_f – Allegro 5 API"
---

<p>al_unmap_rgba_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_unmap_rgba_f(ALLEGRO_COLOR color,
   float *r, float *g, float *b, float *a)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves components of an ALLEGRO_COLOR(3alleg5). Components will range from 0.0f-1.0f.</p>
<p>This function can be called before Allegro is initialized.</p> <h2>SEE ALSO</h2>
<p>al_unmap_rgba(3alleg5), al_unmap_rgb(3alleg5), al_unmap_rgb_f(3alleg5)</p>
