---
title: "al_build_camera_transform(3)"
name: "al_build_camera_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_build_camera_transform/"
description: "al_build_camera_transform – Allegro 5 API"
---

<p>al_build_camera_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_build_camera_transform(ALLEGRO_TRANSFORM *trans,
   float position_x, float position_y, float position_z,
   float look_x, float look_y, float look_z,
   float up_x, float up_y, float up_z)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Builds a transformation which can be used to transform 3D coordinates in world space to camera space. This involves translation and a rotation. The function expects three coordinate triplets: The camera’s position, the position the camera is looking at and an up vector. The up vector does not need to be of unit length and also does not need to be perpendicular to the view direction - it can usually just be the world up direction (most commonly 0/1/0).</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>al_build_camera_transform(&amp;t,
    1, 1, 1,
    5, 5, 5,
    0, 1, 0);
    </pre> </dd>
</dl>
<p>This create a transformation for a camera standing at 1/1/1 and looking towards 5/5/5.</p> <p><i>Note</i>: If the <i>position</i> and <i>look</i> parameters are identical, or if the <i>up</i> direction is parallel to the view direction, an identity matrix is created.</p> <p>Another example which will simply re-create the identity matrix:</p>
<dl> 
 
<dd> <pre>al_build_camera_transform(&amp;t,
    0, 0, 0,
    0, 0, -1,
    0, 1, 0);
    </pre> </dd>
</dl>
<p>An example where the up vector will cause the camera to lean (roll) by 45 degrees:</p>
<dl> 
 
<dd> <pre>al_build_camera_transform(&amp;t,
    1, 1, 1,
    5, 5, 5,
    1, 1, 0);
    </pre> </dd>
</dl>
<p>Since 5.1.9</p> <h2>SEE ALSO</h2>
<p>al_translate_transform_3d(3alleg5), al_rotate_transform_3d(3alleg5), al_scale_transform_3d(3alleg5), al_compose_transform(3alleg5), al_use_transform(3alleg5)</p>
