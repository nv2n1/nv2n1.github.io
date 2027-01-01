---
title: "al_transform_coordinates(3)"
name: "al_transform_coordinates"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_transform_coordinates/"
description: "al_transform_coordinates – Allegro 5 API"
---

<p>al_transform_coordinates – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_transform_coordinates(const ALLEGRO_TRANSFORM *trans, float *x, float *y)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Transform a pair of coordinates.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to use</dd> 
<dt>•</dt> 
<dd>x, y - Pointers to the coordinates</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_use_transform(3alleg5), al_transform_coordinates_3d(3alleg5)</p>
