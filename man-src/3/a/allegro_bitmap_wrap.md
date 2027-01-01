---
title: "ALLEGRO_BITMAP_WRAP(3)"
name: "allegro_bitmap_wrap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_bitmap_wrap/"
description: "ALLEGRO_BITMAP_WRAP – Allegro 5 API"
---

<p>ALLEGRO_BITMAP_WRAP – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_BITMAP_WRAP {
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Controls the how the pixel color is determined from a texture querying the texture coordinates are outside the usual bounds.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_BITMAP_WRAP_DEFAULT - The default behavior. This corresponds to ALLEGRO_BITMAP_WRAP_REPEAT when using the primitives addon and ALLEGRO_BITMAP_WRAP_CLAMP otherwise.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_BITMAP_WRAP_REPEAT - The texture coordinates get shifted to the opposite edge that they go past.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_BITMAP_WRAP_CLAMP - The texture coordinates get clamped to the edges that they go past.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_BITMAP_WRAP_MIRROR - The texture coordinates get mirrored across the edges that they go past.</dd>
</dl>
