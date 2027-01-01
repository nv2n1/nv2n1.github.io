---
title: "al_color_rgb_to_hsl(3)"
name: "al_color_rgb_to_hsl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_rgb_to_hsl/"
description: "al_color_rgb_to_hsl – Allegro 5 API"
---

<p>al_color_rgb_to_hsl – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
void al_color_rgb_to_hsl(float red, float green, float blue,
   float *hue, float *saturation, float *lightness)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Given an RGB triplet with components in the range 0..1, return the hue in degrees from 0..360 and saturation and lightness in the range 0..1.</p> <h2>SEE ALSO</h2>
<p>al_color_hsl_to_rgb(3alleg5), al_color_hsl(3alleg5)</p>
