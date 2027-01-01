---
title: "al_create_vertex_buffer(3)"
name: "al_create_vertex_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_vertex_buffer/"
description: "al_create_vertex_buffer – Allegro 5 API"
---

<p>al_create_vertex_buffer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
ALLEGRO_VERTEX_BUFFER* al_create_vertex_buffer(ALLEGRO_VERTEX_DECL* decl,
   const void* initial_data, int num_vertices, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a vertex buffer. Can return NULL if the buffer could not be created (e.g. the system only supports write-only buffers).</p> <p><i>Note:</i></p>
<p>This is an advanced feature, often unsupported on lower-end video cards. Be extra mindful of this function failing and make arrangements for fallback drawing functionality or a nice error message for users with such lower-end cards.</p> <p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>decl - Vertex type that this buffer will hold. NULL implies that this buffer will hold ALLEGRO_VERTEX(3alleg5) vertices</dd> 
<dt>•</dt> 
<dd>initial_data - Memory buffer to copy from to initialize the vertex buffer. Can be NULL, in which case the buffer is uninitialized.</dd> 
<dt>•</dt> 
<dd>num_vertices - Number of vertices the buffer will hold</dd> 
<dt>•</dt> 
<dd>flags - A combination of the ALLEGRO_PRIM_BUFFER_FLAGS(3alleg5) flags specifying how this buffer will be created. Passing 0 is the same as passing ALLEGRO_PRIM_BUFFER_STATIC.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.3</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_VERTEX_BUFFER(3alleg5), al_destroy_vertex_buffer(3alleg5)</p>
