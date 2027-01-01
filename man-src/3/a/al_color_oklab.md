---
title: "al_color_oklab(3)"
name: "al_color_oklab"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_oklab/"
description: "al_color_oklab – Allegro 5 API"
---

<p>al_color_oklab – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
ALLEGRO_COLOR al_color_oklab(float l, float a, float b)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return an ALLEGRO_COLOR(3alleg5) structure from Oklab values. The L component corresponds to luminance from 0..1. The a and b components are in the range -1..+1.</p> <p><i>Note:</i></p>
<p>The Oklab color space can represent more colors than are visible in sRGB and therefore conversion may result in RGB values outside of the 0..1 range. You can check for that case with al_is_color_valid(3alleg5).</p> <h2>SINCE</h2>
<p>5.2.8</p> <h2>SEE ALSO</h2>
<p>al_color_oklab_to_rgb(3alleg5), al_color_rgb_to_oklab(3alleg5)</p>
