---
title: "ALLEGRO_VERTEX(3)"
name: "allegro_vertex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_vertex/"
description: "ALLEGRO_VERTEX – Allegro 5 API"
---

<p>ALLEGRO_VERTEX – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
typedef struct ALLEGRO_VERTEX ALLEGRO_VERTEX;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Defines the generic vertex type, with a 3D position, color and texture coordinates for a single texture. Note that at this time, the software driver for this addon cannot render 3D primitives. If you want a 2D only primitive, set z to 0. Note that you must initialize all members of this struct when you’re using it. One exception to this rule are the u and v variables which can be left uninitialized when you are not using textures.</p>
<p><i>Fields:</i></p>
<dl> 
<dt>•</dt> 
<dd>x, y, z - Position of the vertex (float)</dd> 
<dt>•</dt> 
<dd>u, v - Texture coordinates measured in pixels (float)</dd> 
<dt>•</dt> 
<dd>color - ALLEGRO_COLOR(3alleg5) structure, storing the color of the vertex</dd>
</dl> <h2>SEE ALSO</h2>
<p>ALLEGRO_PRIM_ATTR(3alleg5)</p>
