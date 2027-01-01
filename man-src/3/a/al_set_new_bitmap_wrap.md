---
title: "al_set_new_bitmap_wrap(3)"
name: "al_set_new_bitmap_wrap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_bitmap_wrap/"
description: "al_set_new_bitmap_wrap – Allegro 5 API"
---

<p>al_set_new_bitmap_wrap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_bitmap_wrap(ALLEGRO_BITMAP_WRAP u, ALLEGRO_BITMAP_WRAP v)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the texture wrapping settings for newly created bitmaps (on the current thread). Typically you take advantage of this feature either via the primitives addon (see al_draw_prim(3alleg5) and others) or via custom shaders (see ALLEGRO_SHADER(3alleg5)).</p> <p><i>Note:</i> In the context of custom shaders, Direct3D and OpenGL have different granularities for controlling this setting. Direct3D sets wrapping setting for each sampler separately, while OpenGL sets it per-texture. This interacts particularly poorly with the primitives addon which (for backwards compatibility) alters the wrapping setting. To minimize this issue, use a wrapping setting that’s not ALLEGRO_BITMAP_WRAP_DEFAULT.</p> <h2>SINCE</h2>
<p>5.2.8</p> <p><i>[Unstable API]:</i> This is an experimental feature.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_BITMAP_WRAP(3alleg5)</p>
