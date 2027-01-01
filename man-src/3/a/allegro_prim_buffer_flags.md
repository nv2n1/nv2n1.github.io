---
title: "ALLEGRO_PRIM_BUFFER_FLAGS(3)"
name: "allegro_prim_buffer_flags"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_prim_buffer_flags/"
description: "ALLEGRO_PRIM_BUFFER_FLAGS – Allegro 5 API"
---

<p>ALLEGRO_PRIM_BUFFER_FLAGS – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
typedef enum ALLEGRO_PRIM_BUFFER_FLAGS
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Flags to specify how to create a vertex or an index buffer.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_BUFFER_STREAM - Hints to the driver that the buffer is written to often, but used only a few times per frame</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_BUFFER_STATIC - Hints to the driver that the buffer is written to once and is used often</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_BUFFER_DYNAMIC - Hints to the driver that the buffer is written to often and is used often</dd> 
<dt>•</dt> 
<dd>ALLEGRO_PRIM_BUFFER_READWRITE - Specifies that you want to be able read from this buffer. By default this is disabled for performance. Some platforms (like OpenGL ES) do not support reading from vertex buffers, so if you pass this flag to al_create_vertex_buffer or al_create_index_buffer the call will fail.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.3</p> <h2>SEE ALSO</h2>
<p>al_create_vertex_buffer(3alleg5), al_create_index_buffer(3alleg5)</p>
