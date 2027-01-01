---
title: "al_get_window_borders(3)"
name: "al_get_window_borders"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_window_borders/"
description: "al_get_window_borders – Allegro 5 API"
---

<p>al_get_window_borders – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_get_window_borders(ALLEGRO_DISPLAY *display, int *left, int *top, int *right, int *bottom)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>If that information is available returns TRUE and fills in the size of the window borders. You can pass NULL for borders you do not want to retrieve.</p>
<p>If the border information is not available returns FALSE.</p> <p><i>[Unstable API]:</i> This is an experimental feature and currently only partially works on X11 and Windows. The meaning of the upper border may change when menus are present.</p> <h2>SEE ALSO</h2>
<p>al_set_window_position(3alleg5), al_get_window_position(3alleg5)</p> <h2>SINCE</h2>
<p>5.2.9</p>
