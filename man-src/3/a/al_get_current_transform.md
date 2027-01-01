---
title: "al_get_current_transform(3)"
name: "al_get_current_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_current_transform/"
description: "al_get_current_transform – Allegro 5 API"
---

<p>al_get_current_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const ALLEGRO_TRANSFORM *al_get_current_transform(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the transformation of the current target bitmap, as set by al_use_transform(3alleg5). If there is no target bitmap, this function returns NULL.</p>
<p><i>Returns:</i> A pointer to the current transformation.</p> <h2>SEE ALSO</h2>
<p>al_get_current_projection_transform(3alleg5)</p>
