---
title: "al_get_current_inverse_transform(3)"
name: "al_get_current_inverse_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_current_inverse_transform/"
description: "al_get_current_inverse_transform – Allegro 5 API"
---

<p>al_get_current_inverse_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const ALLEGRO_TRANSFORM *al_get_current_inverse_transform(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the inverse of the current transformation of the target bitmap. If there is no target bitmap, this function returns NULL.</p>
<p>This is similar to calling al_invert_transform(al_get_current_transform()) but the result of this function is cached.</p> <p><i>Note</i>: Allegro’s transformation inversion functions work correctly only with 2D transformations.</p> <h2>SINCE</h2>
<p>5.1.0</p>
