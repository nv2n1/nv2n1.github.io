---
title: "al_get_touch_input_state(3)"
name: "al_get_touch_input_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_touch_input_state/"
description: "al_get_touch_input_state – Allegro 5 API"
---

<p>al_get_touch_input_state – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_get_touch_input_state(ALLEGRO_TOUCH_INPUT_STATE *ret_state)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Gets the current touch input state. The touch information is copied into the ALLEGRO_TOUCH_INPUT_STATE(3alleg5) you provide to this function.</p> <h2>SINCE</h2>
<p>5.1.0</p>
