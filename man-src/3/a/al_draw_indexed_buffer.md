---
title: "al_draw_indexed_buffer(3)"
name: "al_draw_indexed_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_indexed_buffer/"
description: "al_draw_indexed_buffer – Allegro 5 API"
---

<p>al_draw_indexed_buffer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
int al_draw_indexed_buffer(ALLEGRO_VERTEX_BUFFER* vertex_buffer,
   ALLEGRO_BITMAP* texture, ALLEGRO_INDEX_BUFFER* index_buffer,
   int start, int end, int type)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a subset of the passed vertex buffer. This function uses an index buffer to specify which vertices to use. Both buffers must not be locked. Additionally, to draw onto memory bitmaps or with memory bitmap textures both buffers must support reading (i.e. they must be created with the ALLEGRO_PRIM_BUFFER_READWRITE).</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>vertex_buffer - Vertex buffer to draw</dd> 
<dt>•</dt> 
<dd>texture - Texture to use, pass NULL to use only color shaded primitves</dd> 
<dt>•</dt> 
<dd>index_buffer - Index buffer to use</dd> 
<dt>•</dt> 
<dd>start - Start index of the subset of the index buffer to draw</dd> 
<dt>•</dt> 
<dd>end - One past the last index of the subset of the index buffer to draw</dd> 
<dt>•</dt> 
<dd>type - A member of the ALLEGRO_PRIM_TYPE(3alleg5) enumeration, specifying what kind of primitive to draw. Note that ALLEGRO_PRIM_LINE_LOOP and ALLEGRO_PRIM_POINT_LIST are not supported.</dd>
</dl>
<p><i>Returns:</i> Number of primitives drawn</p> <h2>SINCE</h2>
<p>5.1.8</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_VERTEX_BUFFER(3alleg5), ALLEGRO_INDEX_BUFFER(3alleg5), ALLEGRO_PRIM_TYPE(3alleg5)</p>
