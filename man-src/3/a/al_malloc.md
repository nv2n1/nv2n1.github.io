---
title: "al_malloc(3)"
name: "al_malloc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_malloc/"
description: "al_malloc – Allegro 5 API"
---

<p>al_malloc – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
#define al_malloc(n) \
   (al_malloc_with_context((n), __LINE__, __FILE__, __func__))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like malloc() in the C standard library, but the implementation may be overridden.</p>
<p>This is a macro.</p> <h2>SEE ALSO</h2>
<p>al_free(3alleg5), al_realloc(3alleg5), al_calloc(3alleg5), al_malloc_with_context(3alleg5), al_set_memory_interface(3alleg5)</p>
