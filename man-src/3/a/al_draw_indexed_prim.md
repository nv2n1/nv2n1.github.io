---
title: "al_draw_indexed_prim(3)"
name: "al_draw_indexed_prim"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_indexed_prim/"
description: "al_draw_indexed_prim – Allegro 5 API"
---

<p>al_draw_indexed_prim – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
int al_draw_indexed_prim(const void* vtxs, const ALLEGRO_VERTEX_DECL* decl,
   ALLEGRO_BITMAP* texture, const int* indices, int num_vtx, int type)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a subset of the passed vertex array. This function uses an index array to specify which vertices to use.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>texture - Texture to use, pass NULL to use only color shaded primitves</dd> 
<dt>•</dt> 
<dd>vtxs - Pointer to an array of vertices</dd> 
<dt>•</dt> 
<dd>decl - Pointer to a vertex declaration. If set to NULL, the vtxs are assumed to be of the ALLEGRO_VERTEX type</dd> 
<dt>•</dt> 
<dd>indices - An array of indices into the vertex array</dd> 
<dt>•</dt> 
<dd>num_vtx - Number of indices from the indices array you want to draw</dd> 
<dt>•</dt> 
<dd>type - A member of the ALLEGRO_PRIM_TYPE(3alleg5) enumeration, specifying what kind of primitive to draw</dd>
</dl>
<p><i>Returns:</i> Number of primitives drawn</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_VERTEX(3alleg5), ALLEGRO_PRIM_TYPE(3alleg5), ALLEGRO_VERTEX_DECL(3alleg5), al_draw_prim(3alleg5)</p>
