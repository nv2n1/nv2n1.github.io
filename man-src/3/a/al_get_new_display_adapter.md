---
title: "al_get_new_display_adapter(3)"
name: "al_get_new_display_adapter"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_new_display_adapter/"
description: "al_get_new_display_adapter – Allegro 5 API"
---

<p>al_get_new_display_adapter – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_new_display_adapter(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Gets the video adapter index where new displays will be created by the calling thread, if previously set with al_set_new_display_adapter(3alleg5). Otherwise returns ALLEGRO_DEFAULT_DISPLAY_ADAPTER.</p> <h2>SEE ALSO</h2>
<p>al_set_new_display_adapter(3alleg5)</p>
