---
title: "al_set_render_state(3)"
name: "al_set_render_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_render_state/"
description: "al_set_render_state – Allegro 5 API"
---

<p>al_set_render_state – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_render_state(ALLEGRO_RENDER_STATE state, int value)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set one of several render attributes; see ALLEGRO_RENDER_STATE(3alleg5) for details.</p>
<p>This function does nothing if the target bitmap is a memory bitmap.</p> <h2>SINCE</h2>
<p>5.1.2</p> <h2>SEE ALSO</h2>
<p>al_get_render_state(3alleg5), ALLEGRO_RENDER_STATE(3alleg5), ALLEGRO_RENDER_FUNCTION(3alleg5), ALLEGRO_WRITE_MASK_FLAGS(3alleg5)</p>
