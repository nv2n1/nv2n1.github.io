---
title: "al_realloc(3)"
name: "al_realloc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_realloc/"
description: "al_realloc – Allegro 5 API"
---

<p>al_realloc – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
#define al_realloc(p, n) \
   (al_realloc_with_context((p), (n), __LINE__, __FILE__, __func__))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like realloc() in the C standard library, but the implementation may be overridden.</p>
<p>This is a macro.</p> <h2>SEE ALSO</h2>
<p>al_malloc(3alleg5), al_realloc_with_context(3alleg5)</p>
