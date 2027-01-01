---
title: "al_transform_coordinates_3d(3)"
name: "al_transform_coordinates_3d"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_transform_coordinates_3d/"
description: "al_transform_coordinates_3d – Allegro 5 API"
---

<p>al_transform_coordinates_3d – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_transform_coordinates_3d(const ALLEGRO_TRANSFORM *trans,
   float *x, float *y, float *z)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Transform x, y, z coordinates.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to use</dd> 
<dt>•</dt> 
<dd>x, y, z - Pointers to the coordinates</dd>
</dl>
<p>Note: If you are using a projection transform you most likely will want to use al_transform_coordinates_3d_projective(3alleg5) instead.</p>
<p>Since 5.1.9</p> <h2>SEE ALSO</h2>
<p>al_use_transform(3alleg5), al_transform_coordinates(3alleg5)</p>
