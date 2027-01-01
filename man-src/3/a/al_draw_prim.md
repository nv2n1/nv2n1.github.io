---
title: "al_draw_prim(3)"
name: "al_draw_prim"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_prim/"
description: "al_draw_prim – Allegro 5 API"
---

<p>al_draw_prim – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
int al_draw_prim(const void* vtxs, const ALLEGRO_VERTEX_DECL* decl,
   ALLEGRO_BITMAP* texture, int start, int end, int type)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a subset of the passed vertex array.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>texture - Texture to use, pass NULL to use only color shaded primitves</dd> 
<dt>•</dt> 
<dd>vtxs - Pointer to an array of vertices</dd> 
<dt>•</dt> 
<dd>decl - Pointer to a [vertex declaration]al_create_vertex_decl(3alleg5). If set to NULL, the vertices are assumed to be of the ALLEGRO_VERTEX(3alleg5) type</dd> 
<dt>•</dt> 
<dd>start - Start index of the subset of the vertex array to draw</dd> 
<dt>•</dt> 
<dd>end - One past the last index of the subset of the vertex array to draw</dd> 
<dt>•</dt> 
<dd>type - A member of the ALLEGRO_PRIM_TYPE(3alleg5) enumeration, specifying what kind of primitive to draw</dd>
</dl>
<p><i>Returns:</i> Number of primitives drawn</p>
<p>For example to draw a textured triangle you could use:</p>
<dl> 
 
<dd> <pre>ALLEGRO_COLOR white = al_map_rgb_f(1, 1, 1);
ALLEGRO_VERTEX v[] = {
   {.x = 128, .y = 0, .z = 0, .color = white, .u = 128, .v = 0},
   {.x = 0, .y = 256, .z = 0, .color = white, .u = 0, .v = 256},
   {.x = 256, .y = 256, .z = 0, .color = white, .u = 256, .v = 256}};
al_draw_prim(v, NULL, texture, 0, 3, ALLEGRO_PRIM_TRIANGLE_LIST);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>ALLEGRO_VERTEX(3alleg5), ALLEGRO_PRIM_TYPE(3alleg5), ALLEGRO_VERTEX_DECL(3alleg5), al_draw_indexed_prim(3alleg5)</p>
