---
title: "al_build_transform(3)"
name: "al_build_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_build_transform/"
description: "al_build_transform – Allegro 5 API"
---

<p>al_build_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_build_transform(ALLEGRO_TRANSFORM *trans, float x, float y,
   float sx, float sy, float theta)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Builds a transformation given some parameters. This call is equivalent to calling the transformations in this order: make identity, rotate, scale, translate. This method is faster, however, than actually calling those functions.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to alter</dd> 
<dt>•</dt> 
<dd>x, y - Translation</dd> 
<dt>•</dt> 
<dd>sx, sy - Scale</dd> 
<dt>•</dt> 
<dd>theta - Rotation angle in radians</dd>
</dl> <p><i>Note</i>: this function was previously documented to be equivalent to a different (and more useful) order of operations: identity, scale, rotate, translate.</p> <h2>SEE ALSO</h2>
<p>al_translate_transform(3alleg5), al_rotate_transform(3alleg5), al_scale_transform(3alleg5), al_compose_transform(3alleg5)</p>
