---
title: "ALLEGRO_INDEX_BUFFER(3)"
name: "allegro_index_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_index_buffer/"
description: "ALLEGRO_INDEX_BUFFER – Allegro 5 API"
---

<p>ALLEGRO_INDEX_BUFFER – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
typedef struct ALLEGRO_INDEX_BUFFER ALLEGRO_INDEX_BUFFER;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A GPU index buffer that you can use to store indices of vertices in a vertex buffer on the GPU instead of uploading them afresh during every drawing operation.</p> <h2>SINCE</h2>
<p>5.1.8</p> <h2>SEE ALSO</h2>
<p>al_create_index_buffer(3alleg5), al_destroy_index_buffer(3alleg5)</p>
