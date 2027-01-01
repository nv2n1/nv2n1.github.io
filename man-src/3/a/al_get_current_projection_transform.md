---
title: "al_get_current_projection_transform(3)"
name: "al_get_current_projection_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_current_projection_transform/"
description: "al_get_current_projection_transform – Allegro 5 API"
---

<p>al_get_current_projection_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const ALLEGRO_TRANSFORM *al_get_current_projection_transform(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>If there is no target bitmap, this function returns NULL.</p>
<p><i>Returns:</i> A pointer to the current transformation.</p> <h2>SINCE</h2>
<p>5.1.9</p> <h2>SEE ALSO</h2>
<p>al_use_projection_transform(3alleg5)</p>
