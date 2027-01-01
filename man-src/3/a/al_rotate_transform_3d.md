---
title: "al_rotate_transform_3d(3)"
name: "al_rotate_transform_3d"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_rotate_transform_3d/"
description: "al_rotate_transform_3d – Allegro 5 API"
---

<p>al_rotate_transform_3d – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_rotate_transform_3d(ALLEGRO_TRANSFORM *trans,
   float x, float y, float z, float angle)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Combines the given transformation with a transformation which rotates coordinates around the given vector by the given angle in radians.</p>
<p>Note: The vector is assumed to be of unit length (otherwise it will also incur a scale).</p> <h2>SINCE</h2>
<p>5.1.3</p>
