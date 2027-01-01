---
title: "al_get_video_position(3)"
name: "al_get_video_position"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_video_position/"
description: "al_get_video_position – Allegro 5 API"
---

<p>al_get_video_position – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_video.h&gt;
double al_get_video_position(ALLEGRO_VIDEO *video, ALLEGRO_VIDEO_POSITION_TYPE which)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the current position of the video stream in seconds since the beginning. The parameter is one of the ALLEGRO_VIDEO_POSITION_TYPE(3alleg5) constants.</p> <h2>SINCE</h2>
<p>5.1.0</p>
