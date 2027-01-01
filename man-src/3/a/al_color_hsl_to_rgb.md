---
title: "al_color_hsl_to_rgb(3)"
name: "al_color_hsl_to_rgb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_hsl_to_rgb/"
description: "al_color_hsl_to_rgb – Allegro 5 API"
---

<p>al_color_hsl_to_rgb – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
void al_color_hsl_to_rgb(float hue, float saturation, float lightness,
   float *red, float *green, float *blue)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Convert values in HSL color model to RGB color model.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>hue - Color hue angle in the range 0..360</dd> 
<dt>•</dt> 
<dd>saturation - Color saturation in the range 0..1</dd> 
<dt>•</dt> 
<dd>lightness - Color lightness in the range 0..1</dd> 
<dt>•</dt> 
<dd>red, green, blue - returned RGB values in the range 0..1</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_color_rgb_to_hsl(3alleg5), al_color_hsl(3alleg5), al_color_hsv_to_rgb(3alleg5)</p>
