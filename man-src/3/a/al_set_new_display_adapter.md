---
title: "al_set_new_display_adapter(3)"
name: "al_set_new_display_adapter"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_display_adapter/"
description: "al_set_new_display_adapter – Allegro 5 API"
---

<p>al_set_new_display_adapter – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_display_adapter(int adapter)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the adapter to use for new displays created by the calling thread. The adapter has a monitor attached to it. Information about the monitor can be gotten using al_get_num_video_adapters(3alleg5) and al_get_monitor_info(3alleg5).</p>
<p>To return to the default behaviour, pass ALLEGRO_DEFAULT_DISPLAY_ADAPTER.</p> <h2>SEE ALSO</h2>
<p>al_get_num_video_adapters(3alleg5), al_get_monitor_info(3alleg5)</p>
