---
title: "ALLEGRO_AUDIO_EVENT_TYPE(3)"
name: "allegro_audio_event_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_audio_event_type/"
description: "ALLEGRO_AUDIO_EVENT_TYPE – Allegro 5 API"
---

<p>ALLEGRO_AUDIO_EVENT_TYPE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
enum ALLEGRO_AUDIO_EVENT_TYPE
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Events sent by al_get_audio_stream_event_source(3alleg5) or al_get_audio_recorder_event_source(3alleg5).</p> <h3>ALLEGRO_EVENT_AUDIO_STREAM_FRAGMENT</h3>
<p>Sent when a stream fragment is ready to be filled in. See al_get_audio_stream_fragment(3alleg5).</p> <h3>ALLEGRO_EVENT_AUDIO_STREAM_FINISHED</h3>
<p>Sent when a stream is finished.</p> <h3>ALLEGRO_EVENT_AUDIO_RECORDER_FRAGMENT</h3>
<p>Sent after a user-specified number of samples have been recorded. Convert this to ALLEGRO_AUDIO_RECORDER_EVENT(3alleg5) via al_get_audio_recorder_event(3alleg5).</p>
<p>You must always check the values for the buffer and samples as they are not guaranteed to be exactly what was originally specified.</p> <h2>SINCE</h2>
<p>5.1.1</p> <p><i>[Unstable API]:</i> The API may need a slight redesign.</p>
