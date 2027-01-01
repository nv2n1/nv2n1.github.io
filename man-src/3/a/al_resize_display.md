---
title: "al_resize_display(3)"
name: "al_resize_display"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_resize_display/"
description: "al_resize_display – Allegro 5 API"
---

<p>al_resize_display – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_resize_display(ALLEGRO_DISPLAY *display, int width, int height)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Resize the display. Returns true on success, or false on error. This works on both fullscreen and windowed displays, regardless of the ALLEGRO_RESIZABLE flag.</p>
<p>Adjusts the clipping rectangle to the full size of the backbuffer.</p> <h2>SEE ALSO</h2>
<p>al_acknowledge_resize(3alleg5)</p>
