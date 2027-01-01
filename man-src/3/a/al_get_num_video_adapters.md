---
title: "al_get_num_video_adapters(3)"
name: "al_get_num_video_adapters"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_num_video_adapters/"
description: "al_get_num_video_adapters – Allegro 5 API"
---

<p>al_get_num_video_adapters – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_num_video_adapters(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get the number of video “adapters” attached to the computer. Each video card attached to the computer counts as one or more adapters. An adapter is thus really a video port that can have a monitor connected to it.</p>
<p>On Windows, use al_set_new_display_flags(3alleg5) to switch between Direct3D and OpenGL backends, which will often have different adapters available.</p> <h2>SEE ALSO</h2>
<p>al_get_monitor_info(3alleg5)</p>
