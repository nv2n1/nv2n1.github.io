---
title: "al_transform_coordinates_3d_projective(3)"
name: "al_transform_coordinates_3d_projective"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_transform_coordinates_3d_projective/"
description: "al_transform_coordinates_3d_projective – Allegro 5 API"
---

<p>al_transform_coordinates_3d_projective – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_transform_coordinates_3d_projective(const ALLEGRO_TRANSFORM *trans,
   float *x, float *y, float *z)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Transform x, y, z as homogeneous coordinates. This is the same as using al_transform_coordinates_4d(3alleg5) with the w coordinate set to 1, then dividing x, y, z by the resulting w. This will provide the same normalized coordinates Allegro will draw to when a projective transform is in effect as set with al_use_projection_transform(3alleg5). To get the actual pixel coordinates from those translate and scale like so (w and h would be the pixel dimensions of the target bitmap):</p>
<dl> 
 
<dd> <pre>x = w / 2 + x * w / 2
y = h / 2 - y * h / 2
    </pre> </dd>
</dl>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to use</dd> 
<dt>•</dt> 
<dd>x, y, z - Pointers to the coordinates</dd>
</dl>
<p>Example:</p>
<dl> 
 
<dd> <pre>ALLEGRO_TRANSFORM t2;
al_copy_transform(&amp;t2, al_get_current_transform());
al_compose_transform(&amp;t2, al_get_current_projection_transform());
ALLEGRO_TRANSFORM t3;
al_identity_transform(&amp;t3);
al_scale_transform(&amp;t3, 0.5, -0.5);
al_translate_transform(&amp;t3, 0.5, 0.5);
al_scale_transform(&amp;t3, al_get_bitmap_width(al_get_target_bitmap()),
                   al_get_bitmap_height(al_get_target_bitmap()));
al_transform_coordinates_3d_projective(&amp;t2, &amp;x, &amp;y, &amp;z);
// x, y now contain normalized coordinates
al_transform_coordinates(&amp;t3, &amp;x, &amp;y);
// x, y now contain pixel coordinates
    </pre> </dd>
</dl>
<p>Since 5.2.4</p> <h2>SEE ALSO</h2>
<p>al_use_transform(3alleg5), al_transform_coordinates(3alleg5), al_transform_coordinates_3d(3alleg5), al_use_projection_transform(3alleg5)</p>
