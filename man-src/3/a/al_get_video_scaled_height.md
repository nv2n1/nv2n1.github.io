---
title: "al_get_video_scaled_height(3)"
name: "al_get_video_scaled_height"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_video_scaled_height/"
description: "al_get_video_scaled_height – Allegro 5 API"
---

<p>al_get_video_scaled_height – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_video.h&gt;
float al_get_video_scaled_height(ALLEGRO_VIDEO *video)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the height with which the video frame should be drawn. Videos often do not use square pixels, so this will may return a value larger than the height of the frame bitmap.</p> <h2>SEE ALSO</h2>
<p>al_get_video_frame(3alleg5)</p> <h2>SINCE</h2>
<p>5.1.12</p>
