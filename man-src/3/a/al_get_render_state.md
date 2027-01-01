---
title: "al_get_render_state(3)"
name: "al_get_render_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_render_state/"
description: "al_get_render_state – Allegro 5 API"
---

<p>al_get_render_state – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_render_state(ALLEGRO_RENDER_STATE state)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns one of several render attributes; see ALLEGRO_RENDER_STATE(3alleg5) for details.</p>
<p>This function will return -1 when there is no current display.</p> <h2>SINCE</h2>
<p>5.2.10</p> <h2>SEE ALSO</h2>
<p>al_set_render_state(3alleg5), ALLEGRO_RENDER_STATE(3alleg5), ALLEGRO_RENDER_FUNCTION(3alleg5), ALLEGRO_WRITE_MASK_FLAGS(3alleg5)</p>
