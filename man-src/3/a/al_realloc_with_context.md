---
title: "al_realloc_with_context(3)"
name: "al_realloc_with_context"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_realloc_with_context/"
description: "al_realloc_with_context – Allegro 5 API"
---

<p>al_realloc_with_context – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void *al_realloc_with_context(void *ptr, size_t n,
   int line, const char *file, const char *func)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This calls realloc() from the Allegro library (this matters on Windows), unless overridden with al_set_memory_interface(3alleg5),</p>
<p>Generally you should use the al_realloc(3alleg5) macro.</p>
