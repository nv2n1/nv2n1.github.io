---
title: "al_get_display_mode(3)"
name: "al_get_display_mode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_display_mode/"
description: "al_get_display_mode – Allegro 5 API"
---

<p>al_get_display_mode – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_DISPLAY_MODE *al_get_display_mode(int index, ALLEGRO_DISPLAY_MODE *mode)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves a fullscreen mode. Display parameters should not be changed between a call of al_get_num_display_modes(3alleg5) and al_get_display_mode(3alleg5). index must be between 0 and the number returned from al_get_num_display_modes-1. mode must be an allocated ALLEGRO_DISPLAY_MODE structure. This function will return NULL on failure, and the mode parameter that was passed in on success.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_DISPLAY_MODE(3alleg5), al_get_num_display_modes(3alleg5)</p>
