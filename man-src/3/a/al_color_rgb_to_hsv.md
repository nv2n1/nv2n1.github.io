---
title: "al_color_rgb_to_hsv(3)"
name: "al_color_rgb_to_hsv"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_rgb_to_hsv/"
description: "al_color_rgb_to_hsv – Allegro 5 API"
---

<p>al_color_rgb_to_hsv – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
void al_color_rgb_to_hsv(float red, float green, float blue,
   float *hue, float *saturation, float *value)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Given an RGB triplet with components in the range 0..1, return the hue in degrees from 0..360 and saturation and value in the range 0..1.</p> <h2>SEE ALSO</h2>
<p>al_color_hsv_to_rgb(3alleg5), al_color_hsv(3alleg5)</p>
