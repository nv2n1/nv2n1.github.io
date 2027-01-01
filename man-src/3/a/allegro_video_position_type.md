---
title: "ALLEGRO_VIDEO_POSITION_TYPE(3)"
name: "allegro_video_position_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_video_position_type/"
description: "ALLEGRO_VIDEO_POSITION_TYPE – Allegro 5 API"
---

<p>ALLEGRO_VIDEO_POSITION_TYPE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_video.h&gt;
typedef enum ALLEGRO_VIDEO_POSITION_TYPE ALLEGRO_VIDEO_POSITION_TYPE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Used with al_get_video_position(3alleg5) to specify which position to retrieve. If these get out of sync, audio and video may be out of sync in the display of the video.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_VIDEO_POSITION_ACTUAL - The amount of time the video has been playing. If the video has audio then this value can be ahead of ALLEGRO_VIDEO_POSITION_VIDEO_DECODE when video decoding lags.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_VIDEO_POSITION_VIDEO_DECODE - The amount of video that has been decoded. This may lag behind the “actual” and audio positions if decoding is slower than realtime.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_VIDEO_POSITION_AUDIO_DECODE - The amount of audio that has been decoded. This may be the same as ALLEGRO_VIDEO_POSITION_ACTUAL if audio decode is driving the position, which is common to keep audio and video in sync.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.11</p>
