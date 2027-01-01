---
title: "al_color_lab(3)"
name: "al_color_lab"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_lab/"
description: "al_color_lab – Allegro 5 API"
---

<p>al_color_lab – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
ALLEGRO_COLOR al_color_lab(float l, float a, float b)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return an ALLEGRO_COLOR(3alleg5) structure from CIE L*a*b* values. The L* component corresponds to luminance from 0..1. The a* and b* components are in the range -1..+1.</p> <p><i>Note:</i></p>
<p>The L*a*b* color space can represent more colors than are visible in sRGB and therefore conversion may result in RGB values outside of the 0..1 range. You can check for that case with al_is_color_valid(3alleg5).</p> <p><i>Note:</i></p>
<p>In some literature the range of L* is 0 to 100 and a* and b* are from -100 to +100. In that case divide all components by 100 before passing them to this function.</p> <h2>SINCE</h2>
<p>5.2.3</p> <h2>SEE ALSO</h2>
<p>al_color_lab_to_rgb(3alleg5), al_color_rgb_to_lab(3alleg5)</p>
