---
title: "al_create_mouse_cursor(3)"
name: "al_create_mouse_cursor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_mouse_cursor/"
description: "al_create_mouse_cursor – Allegro 5 API"
---

<p>al_create_mouse_cursor – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_MOUSE_CURSOR *al_create_mouse_cursor(ALLEGRO_BITMAP *bmp,
   int x_focus, int y_focus)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a mouse cursor from the bitmap provided. x_focus and y_focus describe the bit of the cursor that will represent the actual mouse position.</p>
<p>Returns a pointer to the cursor on success, or NULL on failure.</p> <h2>SEE ALSO</h2>
<p>al_set_mouse_cursor(3alleg5), al_destroy_mouse_cursor(3alleg5)</p>
