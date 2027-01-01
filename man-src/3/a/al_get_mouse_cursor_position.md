---
title: "al_get_mouse_cursor_position(3)"
name: "al_get_mouse_cursor_position"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_mouse_cursor_position/"
description: "al_get_mouse_cursor_position – Allegro 5 API"
---

<p>al_get_mouse_cursor_position – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_get_mouse_cursor_position(int *ret_x, int *ret_y)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>On platforms where this information is available, this function returns the global location of the mouse cursor, relative to the desktop. You should not normally use this function, as the information is not useful except for special scenarios as moving a window.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_can_get_mouse_cursor_position(3alleg5)</p>
