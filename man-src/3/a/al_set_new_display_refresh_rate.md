---
title: "al_set_new_display_refresh_rate(3)"
name: "al_set_new_display_refresh_rate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_display_refresh_rate/"
description: "al_set_new_display_refresh_rate – Allegro 5 API"
---

<p>al_set_new_display_refresh_rate – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_display_refresh_rate(int refresh_rate)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the refresh rate to use when creating new displays on the calling thread. If the refresh rate is not available, al_create_display(3alleg5) will fail. A list of modes with refresh rates can be found with al_get_num_display_modes(3alleg5) and al_get_display_mode(3alleg5).</p>
<p>The default setting is zero (don’t care).</p> <h2>SEE ALSO</h2>
<p>al_get_new_display_refresh_rate(3alleg5)</p>
