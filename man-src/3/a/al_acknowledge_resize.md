---
title: "al_acknowledge_resize(3)"
name: "al_acknowledge_resize"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_acknowledge_resize/"
description: "al_acknowledge_resize – Allegro 5 API"
---

<p>al_acknowledge_resize – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_acknowledge_resize(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>When the user receives a [resize event]ALLEGRO_EVENT_DISPLAY_RESIZE(3alleg5) from a resizable display, if they wish the display to be resized they must call this function to let the graphics driver know that it can now resize the display. Returns true on success.</p>
<p>Adjusts the clipping rectangle to the full size of the backbuffer. This also resets the backbuffers projection transform to default orthographic transform (see al_use_projection_transform(3alleg5)).</p>
<p>Note that a resize event may be outdated by the time you acknowledge it; there could be further resize events generated in the meantime.</p> <h2>SEE ALSO</h2>
<p>al_resize_display(3alleg5), ALLEGRO_EVENT(3alleg5)</p>
