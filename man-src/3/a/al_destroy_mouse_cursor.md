---
title: "al_destroy_mouse_cursor(3)"
name: "al_destroy_mouse_cursor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_mouse_cursor/"
description: "al_destroy_mouse_cursor – Allegro 5 API"
---

<p>al_destroy_mouse_cursor – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_mouse_cursor(ALLEGRO_MOUSE_CURSOR *cursor)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Free the memory used by the given cursor.</p>
<p>Has no effect if cursor is NULL.</p> <h2>SEE ALSO</h2>
<p>al_create_mouse_cursor(3alleg5)</p>
