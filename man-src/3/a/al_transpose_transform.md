---
title: "al_transpose_transform(3)"
name: "al_transpose_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_transpose_transform/"
description: "al_transpose_transform – Allegro 5 API"
---

<p>al_transpose_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_transpose_transform(ALLEGRO_TRANSFORM *trans)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Transposes the matrix of the given transform. This can be used for inversing a rotation transform. For example:</p>
<dl> 
 
<dd> <pre>al_build_camera_transform(camera, 0, 0, 0, x, y, z, xu, yu, zu)
al_copy_transform(inverse, camera)
al_transpose_transform(camera)
// Now &quot;inverse&quot; will be a transformation rotating in the opposite
// direction from &quot;camera&quot;. Note that this only works if the camera
// position is 0/0/0 as in the example.
    </pre> </dd>
</dl> <h2>SINCE</h2>
<p>5.2.5</p>
