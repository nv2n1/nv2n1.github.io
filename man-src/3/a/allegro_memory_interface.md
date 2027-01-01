---
title: "ALLEGRO_MEMORY_INTERFACE(3)"
name: "allegro_memory_interface"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_memory_interface/"
description: "ALLEGRO_MEMORY_INTERFACE – Allegro 5 API"
---

<p>ALLEGRO_MEMORY_INTERFACE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_MEMORY_INTERFACE ALLEGRO_MEMORY_INTERFACE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This structure has the following fields.</p>
<dl> 
 
<dd> <pre>void *(*mi_malloc)(size_t n, int line, const char *file, const char *func);
void (*mi_free)(void *ptr, int line, const char *file, const char *func);
void *(*mi_realloc)(void *ptr, size_t n, int line, const char *file,
                    const char *func);
void *(*mi_calloc)(size_t count, size_t n, int line, const char *file,
                   const char *func);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_set_memory_interface(3alleg5)</p>
