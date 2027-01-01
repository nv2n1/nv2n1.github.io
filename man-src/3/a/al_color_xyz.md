---
title: "al_color_xyz(3)"
name: "al_color_xyz"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_xyz/"
description: "al_color_xyz – Allegro 5 API"
---

<p>al_color_xyz – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
ALLEGRO_COLOR al_color_xyz(float x, float y, float z)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return an ALLEGRO_COLOR(3alleg5) structure from XYZ values. The CIE 1931 XYZ color space consists of three components in the range 0..1. The Y component corresponds to luminance and the X and Z components define the color.</p>
<p>RGB components are always assumed to be in sRGB space.</p> <p><i>Note:</i></p>
<p>The XYZ color space can represent more colors than are visible in sRGB and therefore conversion may result in RGB values outside of the 0..1 range. You can check for that case with al_is_color_valid(3alleg5).</p> <h2>SINCE</h2>
<p>5.2.3</p> <h2>SEE ALSO</h2>
<p>al_color_xyz_to_rgb(3alleg5), al_color_rgb_to_xyz(3alleg5)</p>
