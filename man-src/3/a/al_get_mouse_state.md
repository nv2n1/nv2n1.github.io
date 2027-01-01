---
title: "al_get_mouse_state(3)"
name: "al_get_mouse_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_mouse_state/"
description: "al_get_mouse_state – Allegro 5 API"
---

<p>al_get_mouse_state – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_get_mouse_state(ALLEGRO_MOUSE_STATE *ret_state)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Save the state of the mouse specified at the time the function is called into the given structure.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>ALLEGRO_MOUSE_STATE state;
al_get_mouse_state(&amp;state);
if (state.buttons &amp; 1) {
    /* Primary (e.g. left) mouse button is held. */
    printf(&quot;Mouse position: (%d, %d)\n&quot;, state.x, state.y);
}
if (state.buttons &amp; 2) {
    /* Secondary (e.g. right) mouse button is held. */
}
if (state.buttons &amp; 4) {
    /* Tertiary (e.g. middle) mouse button is held. */
}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>ALLEGRO_MOUSE_STATE(3alleg5), al_get_mouse_state_axis(3alleg5), al_mouse_button_down(3alleg5)</p>
