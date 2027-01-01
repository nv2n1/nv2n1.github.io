---
title: "al_set_display_option(3)"
name: "al_set_display_option"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_display_option/"
description: "al_set_display_option – Allegro 5 API"
---

<p>al_set_display_option – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_display_option(ALLEGRO_DISPLAY *display, int option, int value)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Change an option that was previously set for a display. After displays are created, they take on the options set with al_set_new_display_option(3alleg5). Calling al_set_new_display_option(3alleg5) subsequently only changes options for newly created displays, and doesn’t touch the options of already created displays. al_set_display_option(3alleg5) allows changing some of these values. Not all display options can be changed or changing them will have no effect. Changing options other than those listed below is undefined.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_SUPPORTED_ORIENTATIONS - This can be changed to allow new or restrict previously enabled orientations of the screen/device. See al_set_new_display_option(3alleg5) for more information on this option.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.5</p> <h2>SEE ALSO</h2>
<p>al_set_new_display_option(3alleg5)</p>
