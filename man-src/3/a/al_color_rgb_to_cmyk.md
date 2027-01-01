---
title: "al_color_rgb_to_cmyk(3)"
name: "al_color_rgb_to_cmyk"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_rgb_to_cmyk/"
description: "al_color_rgb_to_cmyk – Allegro 5 API"
---

<p>al_color_rgb_to_cmyk – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
void al_color_rgb_to_cmyk(float red, float green, float blue,
   float *cyan, float *magenta, float *yellow, float *key)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Each RGB color can be represented in CMYK with a K component of 0 with the following formula:</p>
<dl> 
 
<dd> <pre>C = 1 - R
M = 1 - G
Y = 1 - B
K = 0
    </pre> </dd>
</dl>
<p>This function will instead find the representation with the maximal value for K and minimal color components.</p> <h2>SEE ALSO</h2>
<p>al_color_cmyk(3alleg5), al_color_cmyk_to_rgb(3alleg5)</p>
