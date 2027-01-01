---
title: "ALLEGRO_VERTEX_CACHE_SIZE(3)"
name: "allegro_vertex_cache_size"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_vertex_cache_size/"
description: "ALLEGRO_VERTEX_CACHE_SIZE – Allegro 5 API"
---

<p>ALLEGRO_VERTEX_CACHE_SIZE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
#define ALLEGRO_VERTEX_CACHE_SIZE 256
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Defines the size of the transformation vertex cache for the software renderer. If you pass less than this many vertices to the primitive rendering functions you will get a speed boost. This also defines the size of the cache vertex buffer, used for the high-level primitives. This corresponds to the maximum number of line segments that will be used to form them.</p>
