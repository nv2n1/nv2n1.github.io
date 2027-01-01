---
title: "al_scale_transform_3d(3)"
name: "al_scale_transform_3d"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_scale_transform_3d/"
description: "al_scale_transform_3d – Allegro 5 API"
---

<p>al_scale_transform_3d – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_scale_transform_3d(ALLEGRO_TRANSFORM *trans, float sx, float sy,
    float sz)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Combines the given transformation with a transformation which scales coordinates by the given vector.</p> <h2>SINCE</h2>
<p>5.1.3</p> <h2>SEE ALSO</h2>
<p>al_use_projection_transform(3alleg5)</p>
