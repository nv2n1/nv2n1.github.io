---
title: "al_acknowledge_drawing_halt(3)"
name: "al_acknowledge_drawing_halt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_acknowledge_drawing_halt/"
description: "al_acknowledge_drawing_halt – Allegro 5 API"
---

<p>al_acknowledge_drawing_halt – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_acknowledge_drawing_halt(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Call this in response to the ALLEGRO_EVENT_DISPLAY_HALT_DRAWING(3alleg5) event. This is currently necessary for Android and iOS as you are not allowed to draw to your display while it is not being shown. If you do not call this function to let the operating system know that you have stopped drawing or if you call it to late the application likely will be considered misbehaving and get terminated.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT_DISPLAY_HALT_DRAWING(3alleg5)</p>
