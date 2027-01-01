---
title: "al_get_video_frame(3)"
name: "al_get_video_frame"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_video_frame/"
description: "al_get_video_frame – Allegro 5 API"
---

<p>al_get_video_frame – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_video.h&gt;
ALLEGRO_BITMAP *al_get_video_frame(ALLEGRO_VIDEO *video)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the current video frame. The bitmap is owned by the video so do not attempt to free it. The bitmap will stay valid until the next call to al_get_video_frame.</p>
<p>Videos often do not use square pixels so the recommended way to draw a video frame would be using code like this:</p>
<dl> 
 
<dd> <pre>float scale = 1.0; /* Adjust this to fit your target bitmap dimensions. */
ALLEGRO_BITMAP* frame = al_get_video_frame(video);
float sw = al_get_bitmap_width(frame);
float sh = al_get_bitmap_height(frame);
float dw = scale * al_get_video_scaled_width(video);
float dh = scale * al_get_video_scaled_height(video);
al_draw_scaled_bitmap(frame, 0, 0, sw, sh, 0, 0, dw, dh, 0);
    </pre> </dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_get_video_scaled_width(3alleg5), al_get_video_scaled_height(3alleg5)</p>
