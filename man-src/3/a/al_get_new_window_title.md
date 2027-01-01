---
title: "al_get_new_window_title(3)"
name: "al_get_new_window_title"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_new_window_title/"
description: "al_get_new_window_title – Allegro 5 API"
---

<p>al_get_new_window_title – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_get_new_window_title(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the title that will be used when a new display is created. This returns the value that al_set_window_title(3alleg5) was called with. If that function wasn’t called yet, the value of al_get_app_name(3alleg5) is returned as a default. The current implementation returns a pointer to a static buffer of which you should make a copy if you want to modify it.</p> <h2>SEE ALSO</h2>
<p>al_set_window_title(3alleg5), al_set_new_window_title(3alleg5), al_create_display(3alleg5)</p> <h2>SINCE</h2>
<p>5.1.12</p>
