---
title: "al_set_display_icons(3)"
name: "al_set_display_icons"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_display_icons/"
description: "al_set_display_icons – Allegro 5 API"
---

<p>al_set_display_icons – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_display_icons(ALLEGRO_DISPLAY *display,
   int num_icons, ALLEGRO_BITMAP *icons[])
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Changes the icons associated with the display (window). Multiple icons can be provided for use in different contexts, e.g. window frame, taskbar, alt-tab popup. The number of icons must be at least one.</p> <p><i>Note:</i> If the underlying OS requires an icon of a size not provided then one of the bitmaps will be scaled up or down to the required size. The choice of bitmap is implementation dependent.</p> <h2>SINCE</h2>
<p>5.0.9, 5.1.5</p> <h2>SEE ALSO</h2>
<p>al_set_display_icon(3alleg5), al_set_window_title(3alleg5)</p>
