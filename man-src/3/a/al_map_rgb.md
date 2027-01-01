---
title: "al_map_rgb(3)"
name: "al_map_rgb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_map_rgb/"
description: "al_map_rgb – Allegro 5 API"
---

<p>al_map_rgb – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_COLOR al_map_rgb(
   unsigned char r, unsigned char g, unsigned char b)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Convert r, g, b (ranging from 0-255) into an ALLEGRO_COLOR(3alleg5), using 255 for alpha.</p>
<p>This function can be called before Allegro is initialized.</p> <h2>SEE ALSO</h2>
<p>al_map_rgba(3alleg5), al_map_rgba_f(3alleg5), al_map_rgb_f(3alleg5)</p>
