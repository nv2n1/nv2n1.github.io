---
title: "al_free_with_context(3)"
name: "al_free_with_context"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_free_with_context/"
description: "al_free_with_context – Allegro 5 API"
---

<p>al_free_with_context – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_free_with_context(void *ptr,
   int line, const char *file, const char *func)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This calls free() from the Allegro library (this matters on Windows), unless overridden with al_set_memory_interface(3alleg5).</p>
<p>Generally you should use the al_free(3alleg5) macro.</p>
