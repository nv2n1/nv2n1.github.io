---
title: "al_set_new_window_position(3)"
name: "al_set_new_window_position"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_window_position/"
description: "al_set_new_window_position – Allegro 5 API"
---

<p>al_set_new_window_position – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_window_position(int x, int y)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets where the top left pixel of the client area of newly created windows (non-fullscreen) will be on screen, for displays created by the calling thread. Negative values are allowed on some multihead systems.</p>
<p>To reset to the default behaviour, pass (INT_MAX, INT_MAX).</p> <h2>SEE ALSO</h2>
<p>al_get_new_window_position(3alleg5)</p>
