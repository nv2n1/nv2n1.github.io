---
title: "al_hide_mouse_cursor(3)"
name: "al_hide_mouse_cursor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_hide_mouse_cursor/"
description: "al_hide_mouse_cursor – Allegro 5 API"
---

<p>al_hide_mouse_cursor – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_hide_mouse_cursor(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Hide the mouse cursor in the given display. This has no effect on what the current mouse cursor looks like; it just makes it disappear.</p>
<p>Returns true on success (or if the cursor already was hidden), false otherwise.</p> <h2>SEE ALSO</h2>
<p>al_show_mouse_cursor(3alleg5)</p>
