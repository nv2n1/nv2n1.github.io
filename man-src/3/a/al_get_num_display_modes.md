---
title: "al_get_num_display_modes(3)"
name: "al_get_num_display_modes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_num_display_modes/"
description: "al_get_num_display_modes – Allegro 5 API"
---

<p>al_get_num_display_modes – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_num_display_modes(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get the number of available fullscreen display modes for the current set of display parameters. This will use the values set with al_set_new_display_refresh_rate(3alleg5), and al_set_new_display_flags(3alleg5) to find the number of modes that match. Settings the new display parameters to zero will give a list of all modes for the default driver.</p> <h2>SEE ALSO</h2>
<p>al_get_display_mode(3alleg5)</p>
