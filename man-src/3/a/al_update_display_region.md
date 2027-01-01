---
title: "al_update_display_region(3)"
name: "al_update_display_region"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_update_display_region/"
description: "al_update_display_region – Allegro 5 API"
---

<p>al_update_display_region – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_update_display_region(int x, int y, int width, int height)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Does the same as al_flip_display(3alleg5), but tries to update only the specified region. With many drivers this is not possible, but for some it can improve performance. If this is not supported, this function falls back to the behavior of al_flip_display(3alleg5). You can query the support for this function using al_get_display_option(display, ALLEGRO_UPDATE_DISPLAY_REGION).</p> <h2>SEE ALSO</h2>
<p>al_flip_display(3alleg5), al_get_display_option(3alleg5)</p>
