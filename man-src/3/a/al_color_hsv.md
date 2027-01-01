---
title: "al_color_hsv(3)"
name: "al_color_hsv"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_hsv/"
description: "al_color_hsv – Allegro 5 API"
---

<p>al_color_hsv – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
ALLEGRO_COLOR al_color_hsv(float h, float s, float v)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return an ALLEGRO_COLOR(3alleg5) structure from HSV (hue, saturation, value) values.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>hue - Color hue angle in the range 0..360</dd> 
<dt>•</dt> 
<dd>saturation - Color saturation in the range 0..1</dd> 
<dt>•</dt> 
<dd>value - Color value in the range 0..1</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_color_hsv_to_rgb(3alleg5), al_color_hsl(3alleg5)</p>
