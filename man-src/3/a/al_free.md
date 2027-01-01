---
title: "al_free(3)"
name: "al_free"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_free/"
description: "al_free – Allegro 5 API"
---

<p>al_free – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
#define al_free(p) \
   (al_free_with_context((p), __LINE__, __FILE__, __func__))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like free() in the C standard library, but the implementation may be overridden.</p>
<p>Additionally, on Windows, a memory block allocated by one DLL must be freed from the same DLL. In the few places where an Allegro function returns a pointer that must be freed, you must use al_free(3alleg5) for portability to Windows.</p>
<p>This is a macro.</p> <h2>SEE ALSO</h2>
<p>al_malloc(3alleg5), al_free_with_context(3alleg5)</p>
