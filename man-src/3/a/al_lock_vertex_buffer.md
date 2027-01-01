---
title: "al_lock_vertex_buffer(3)"
name: "al_lock_vertex_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_lock_vertex_buffer/"
description: "al_lock_vertex_buffer – Allegro 5 API"
---

<p>al_lock_vertex_buffer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void* al_lock_vertex_buffer(ALLEGRO_VERTEX_BUFFER* buffer, int offset,
   int length, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Locks a vertex buffer so you can access its data. Will return NULL if the parameters are invalid, if reading is requested from a write only buffer, or if the buffer is already locked.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>buffer - Vertex buffer to lock</dd> 
<dt>•</dt> 
<dd>offset - Vertex index of the start of the locked range</dd> 
<dt>•</dt> 
<dd>length - How many vertices to lock</dd> 
<dt>•</dt> 
<dd>flags - ALLEGRO_LOCK_READONLY, ALLEGRO_LOCK_WRITEONLY or ALLEGRO_LOCK_READWRITE</dd>
</dl> <h2>SINCE</h2>
<p>5.1.3</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_VERTEX_BUFFER(3alleg5), al_unlock_vertex_buffer(3alleg5)</p>
