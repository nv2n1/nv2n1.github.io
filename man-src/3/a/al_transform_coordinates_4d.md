---
title: "al_transform_coordinates_4d(3)"
name: "al_transform_coordinates_4d"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_transform_coordinates_4d/"
description: "al_transform_coordinates_4d – Allegro 5 API"
---

<p>al_transform_coordinates_4d – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_transform_coordinates_4d(const ALLEGRO_TRANSFORM *trans,
   float *x, float *y, float *z, float *w)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Transform x, y, z, w coordinates.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to use</dd> 
<dt>•</dt> 
<dd>x, y, z, w - Pointers to the coordinates</dd>
</dl>
<p>Since 5.2.4</p> <h2>SEE ALSO</h2>
<p>al_use_transform(3alleg5), al_transform_coordinates(3alleg5), al_transform_coordinates_3d(3alleg5)</p>
