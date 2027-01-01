---
title: "al_set_mouse_cursor(3)"
name: "al_set_mouse_cursor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_mouse_cursor/"
description: "al_set_mouse_cursor – Allegro 5 API"
---

<p>al_set_mouse_cursor – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_mouse_cursor(ALLEGRO_DISPLAY *display, ALLEGRO_MOUSE_CURSOR *cursor)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the given mouse cursor to be the current mouse cursor for the given display.</p>
<p>If the cursor is currently `shown' (as opposed to `hidden') the change is immediately visible.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_set_system_mouse_cursor(3alleg5), al_show_mouse_cursor(3alleg5), al_hide_mouse_cursor(3alleg5)</p>
