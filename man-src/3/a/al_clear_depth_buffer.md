---
title: "al_clear_depth_buffer(3)"
name: "al_clear_depth_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_clear_depth_buffer/"
description: "al_clear_depth_buffer – Allegro 5 API"
---

<p>al_clear_depth_buffer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_clear_depth_buffer(float z)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Clear the depth buffer (confined by the clipping rectangle) to the given value. A depth buffer is only available if it was requested with al_set_new_display_option(3alleg5) and the requirement could be met by the al_create_display(3alleg5) call creating the current display. Operations involving the depth buffer are also affected by al_set_render_state(3alleg5).</p>
<p>For example, if ALLEGRO_DEPTH_FUNCTION is set to ALLEGRO_RENDER_LESS then depth buffer value of 1 represents infinite distance, and thus is a good value to use when clearing the depth buffer.</p> <h2>SINCE</h2>
<p>5.1.2</p> <h2>SEE ALSO</h2>
<p>al_clear_to_color(3alleg5), al_set_clipping_rectangle(3alleg5), al_set_render_state(3alleg5), al_set_new_display_option(3alleg5)</p>
