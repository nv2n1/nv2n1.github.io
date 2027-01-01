---
title: "al_calloc(3)"
name: "al_calloc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_calloc/"
description: "al_calloc – Allegro 5 API"
---

<p>al_calloc – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
#define al_calloc(c, n) \
   (al_calloc_with_context((c), (n), __LINE__, __FILE__, __func__))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like calloc() in the C standard library, but the implementation may be overridden.</p>
<p>This is a macro.</p> <h2>SEE ALSO</h2>
<p>al_malloc(3alleg5), al_calloc_with_context(3alleg5)</p>
