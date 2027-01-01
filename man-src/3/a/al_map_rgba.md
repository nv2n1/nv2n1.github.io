---
title: "al_map_rgba(3)"
name: "al_map_rgba"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_map_rgba/"
description: "al_map_rgba – Allegro 5 API"
---

<p>al_map_rgba – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_COLOR al_map_rgba(
   unsigned char r, unsigned char g, unsigned char b, unsigned char a)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Convert r, g, b, a (ranging from 0-255) into an ALLEGRO_COLOR(3alleg5).</p>
<p>This function can be called before Allegro is initialized.</p> <h2>SEE ALSO</h2>
<p>al_map_rgb(3alleg5), al_premul_rgba(3alleg5), al_map_rgb_f(3alleg5)</p>
