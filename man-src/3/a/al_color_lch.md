---
title: "al_color_lch(3)"
name: "al_color_lch"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_lch/"
description: "al_color_lch – Allegro 5 API"
---

<p>al_color_lch – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
ALLEGRO_COLOR al_color_lch(float l, float c, float h)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return an ALLEGRO_COLOR(3alleg5) structure from CIE LCH values. LCH colors are very similar to HSL, with the same meaning of L and H and C corresponding to S. However LCH is more visually uniform. Furthermore, this function expects the angle for H in radians and not in degree.</p>
<p>The CIE LCH color space is a cylindrical representation of the L*a*b* color space. The L component is the same and C and H are computed like this:</p>
<dl> 
 
<dd> <pre>C = sqrt(a * a + b * b)
H = atan2(b, a)
    </pre> </dd>
</dl> <h2>SINCE</h2>
<p>5.2.3</p> <h2>SEE ALSO</h2>
<p>al_color_lch_to_rgb(3alleg5), al_color_rgb_to_lch(3alleg5)</p>
