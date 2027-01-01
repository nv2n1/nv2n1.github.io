---
title: "al_color_linear_to_rgb(3)"
name: "al_color_linear_to_rgb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_linear_to_rgb/"
description: "al_color_linear_to_rgb – Allegro 5 API"
---

<p>al_color_linear_to_rgb – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
void al_color_linear_to_rgb(float r, float g, float b,
    float *red, float *green, float *blue)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Convert linear sRGB color values to gamma corrected (i.e. normal) RGB values.</p> <h2>SINCE</h2>
<p>5.2.8</p> <h2>SEE ALSO</h2>
<p>al_color_linera(3alleg5), al_color_rgb_to_linear(3alleg5)</p>
