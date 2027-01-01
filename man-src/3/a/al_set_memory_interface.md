---
title: "al_set_memory_interface(3)"
name: "al_set_memory_interface"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_memory_interface/"
description: "al_set_memory_interface – Allegro 5 API"
---

<p>al_set_memory_interface – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_memory_interface(ALLEGRO_MEMORY_INTERFACE *memory_interface)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Override the memory management functions with implementations of al_malloc_with_context(3alleg5), al_free_with_context(3alleg5), al_realloc_with_context(3alleg5) and al_calloc_with_context(3alleg5). The context arguments may be used for debugging. The new functions should be thread safe.</p>
<p>If the pointer is NULL, the default behaviour will be restored.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_MEMORY_INTERFACE(3alleg5)</p>
