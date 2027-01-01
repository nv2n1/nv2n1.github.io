---
title: "al_color_rgb_to_linear(3)"
name: "al_color_rgb_to_linear"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_rgb_to_linear/"
description: "al_color_rgb_to_linear – Allegro 5 API"
---

<p>al_color_rgb_to_linear – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
void al_color_rgb_to_linear(float red, float green, float blue,
   float *r, float *g, float *b)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Convert gamma corrected sRGB values (i.e. normal RGB) to linear sRGB space.</p> <h2>SINCE</h2>
<p>5.2.8</p> <h2>SEE ALSO</h2>
<p>al_color_linear(3alleg5), al_color_linear_to_rgb(3alleg5)</p>
