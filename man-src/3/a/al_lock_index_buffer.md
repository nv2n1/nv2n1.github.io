---
title: "al_lock_index_buffer(3)"
name: "al_lock_index_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_lock_index_buffer/"
description: "al_lock_index_buffer – Allegro 5 API"
---

<p>al_lock_index_buffer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void* al_lock_index_buffer(ALLEGRO_INDEX_BUFFER* buffer, int offset,
    int length, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Locks a index buffer so you can access its data. Will return NULL if the parameters are invalid, if reading is requested from a write only buffer and if the buffer is already locked.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>buffer - Index buffer to lock</dd> 
<dt>•</dt> 
<dd>offset - Element index of the start of the locked range</dd> 
<dt>•</dt> 
<dd>length - How many indices to lock</dd> 
<dt>•</dt> 
<dd>flags - ALLEGRO_LOCK_READONLY, ALLEGRO_LOCK_WRITEONLY or ALLEGRO_LOCK_READWRITE</dd>
</dl> <h2>SINCE</h2>
<p>5.1.8</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_INDEX_BUFFER(3alleg5), al_unlock_index_buffer(3alleg5)</p>
