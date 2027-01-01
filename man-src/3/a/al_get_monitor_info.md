---
title: "al_get_monitor_info(3)"
name: "al_get_monitor_info"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_monitor_info/"
description: "al_get_monitor_info – Allegro 5 API"
---

<p>al_get_monitor_info – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_get_monitor_info(int adapter, ALLEGRO_MONITOR_INFO *info)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get information about a monitor’s position on the desktop. adapter is a number from 0 to al_get_num_video_adapters()-1.</p>
<p>On Windows, use al_set_new_display_flags(3alleg5) to switch between Direct3D and OpenGL backends, which will often have different adapters available.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_MONITOR_INFO(3alleg5), al_get_num_video_adapters(3alleg5)</p>
