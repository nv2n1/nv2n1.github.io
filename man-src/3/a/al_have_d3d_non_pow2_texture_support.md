---
title: "al_have_d3d_non_pow2_texture_support(3)"
name: "al_have_d3d_non_pow2_texture_support"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_have_d3d_non_pow2_texture_support/"
description: "al_have_d3d_non_pow2_texture_support – Allegro 5 API"
---

<p>al_have_d3d_non_pow2_texture_support – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_direct3d.h&gt;
bool al_have_d3d_non_pow2_texture_support(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns whether the Direct3D device supports textures whose dimensions are not powers of two.</p>
<p><i>Returns:</i> True if device supports NPOT textures, false otherwise.</p>
