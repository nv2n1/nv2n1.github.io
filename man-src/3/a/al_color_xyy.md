---
title: "al_color_xyy(3)"
name: "al_color_xyy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_xyy/"
description: "al_color_xyy – Allegro 5 API"
---

<p>al_color_xyy – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
ALLEGRO_COLOR al_color_xyy(float x, float y, float y2)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return an ALLEGRO_COLOR(3alleg5) structure from xyY values. The Y component in the xyY color space is the same as the Y in XYZ.</p>
<p>However the x and y values are computed from XYZ like this:</p>
<dl> 
 
<dd> <pre>x = X / (X + Y + Z)
y = Y / (X + Y + Z)
    </pre> </dd>
</dl> <h2>SINCE</h2>
<p>5.2.3</p> <h2>SEE ALSO</h2>
<p>al_color_xyy_to_rgb(3alleg5), al_color_rgb_to_xyy(3alleg5)</p>
