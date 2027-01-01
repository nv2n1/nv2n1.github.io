---
title: "al_mouse_button_down(3)"
name: "al_mouse_button_down"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_mouse_button_down/"
description: "al_mouse_button_down – Allegro 5 API"
---

<p>al_mouse_button_down – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_mouse_button_down(const ALLEGRO_MOUSE_STATE *state, int button)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return true if the mouse button specified was held down in the state specified.</p>
<p>Unlike most things, the first mouse button is numbered 1. As a convenience, the constants ALLEGRO_MOUSE_BUTTON_LEFT, ALLEGRO_MOUSE_BUTTON_RIGHT, ALLEGRO_MOUSE_BUTTON_MIDDLE are provided. However, depending on the hardware there may be more or fewer mouse buttons. You can check al_get_mouse_num_buttons(3alleg5) if you want to be sure.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_MOUSE_STATE(3alleg5), al_get_mouse_state(3alleg5), al_get_mouse_state_axis(3alleg5)</p>
