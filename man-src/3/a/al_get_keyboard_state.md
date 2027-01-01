---
title: "al_get_keyboard_state(3)"
name: "al_get_keyboard_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_keyboard_state/"
description: "al_get_keyboard_state – Allegro 5 API"
---

<p>al_get_keyboard_state – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_get_keyboard_state(ALLEGRO_KEYBOARD_STATE *ret_state)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Save the state of the keyboard specified at the time the function is called into the structure pointed to by <i>ret_state</i>.</p> <h2>SEE ALSO</h2>
<p>al_key_down(3alleg5), al_clear_keyboard_state(3alleg5), ALLEGRO_KEYBOARD_STATE(3alleg5)</p>
