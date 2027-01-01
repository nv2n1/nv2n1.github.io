---
title: "ALLEGRO_VIDEO_EVENT_TYPE(3)"
name: "allegro_video_event_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_video_event_type/"
description: "ALLEGRO_VIDEO_EVENT_TYPE – Allegro 5 API"
---

<p>ALLEGRO_VIDEO_EVENT_TYPE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_video.h&gt;
enum ALLEGRO_VIDEO_EVENT_TYPE
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Events sent by al_get_video_event_source(3alleg5).</p> <h3>ALLEGRO_EVENT_VIDEO_FRAME_SHOW</h3>
<p>This event is sent when it is time to show a new frame. Once you receive this event, you can draw the current frame (as returned by al_get_video_frame(3alleg5)). al_get_video_frame(3alleg5) will continue returning the same frame until the next ALLEGRO_EVENT_VIDEO_FRAME_SHOW is sent.</p>
<dl> 
<dt>user.data1 (ALLEGRO_VIDEO *)</dt> 
<dd>The video which generated the event.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p> <h3>ALLEGRO_EVENT_VIDEO_FINISHED</h3>
<p>This event is sent when the video is finished. Depending on the backend, it may be possible to seek to an earlier part of the video and set the video to play to resume playback.</p>
<dl> 
<dt>user.data1 (ALLEGRO_VIDEO *)</dt> 
<dd>The video which generated the event.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p>
