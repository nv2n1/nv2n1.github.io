---
title: "ALLEGRO_VERTEX_ELEMENT(3)"
name: "allegro_vertex_element"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_vertex_element/"
description: "ALLEGRO_VERTEX_ELEMENT – Allegro 5 API"
---

<p>ALLEGRO_VERTEX_ELEMENT – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
typedef struct ALLEGRO_VERTEX_ELEMENT ALLEGRO_VERTEX_ELEMENT;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A small structure describing a certain element of a vertex. E.g. the position of the vertex, or its color. These structures are used by the al_create_vertex_decl(3alleg5) function to create the vertex declaration. For that they generally occur in an array. The last element of such an array should have the attribute field equal to 0, to signify that it is the end of the array. Here is an example code that would create a declaration describing the ALLEGRO_VERTEX(3alleg5) structure (passing this as vertex declaration to al_draw_prim would be identical to passing NULL):</p>
<dl> 
 
<dd> <pre>/* On compilers without the offsetof keyword you need to obtain the
 * offset with sizeof and make sure to account for packing.
 */
ALLEGRO_VERTEX_ELEMENT elems[] = {
   {ALLEGRO_PRIM_POSITION, ALLEGRO_PRIM_FLOAT_3, offsetof(ALLEGRO_VERTEX, x)},
   {ALLEGRO_PRIM_TEX_COORD_PIXEL, ALLEGRO_PRIM_FLOAT_2, offsetof(ALLEGRO_VERTEX, u)},
   {ALLEGRO_PRIM_COLOR_ATTR, 0, offsetof(ALLEGRO_VERTEX, color)},
   {0, 0, 0}
};
ALLEGRO_VERTEX_DECL* decl = al_create_vertex_decl(elems, sizeof(ALLEGRO_VERTEX));
    </pre> </dd>
</dl>
<p><i>Fields:</i></p>
<dl> 
<dt>•</dt> 
<dd>attribute - A member of the ALLEGRO_PRIM_ATTR(3alleg5) enumeration, specifying what this attribute signifies</dd> 
<dt>•</dt> 
<dd>storage - A member of the ALLEGRO_PRIM_STORAGE(3alleg5) enumeration, specifying how this attribute is stored</dd> 
<dt>•</dt> 
<dd>offset - Offset in bytes from the beginning of the custom vertex structure. The C function offsetof is very useful here.</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_create_vertex_decl(3alleg5), ALLEGRO_VERTEX_DECL(3alleg5), ALLEGRO_PRIM_ATTR(3alleg5), ALLEGRO_PRIM_STORAGE(3alleg5)</p>
