---
title: "al_set_audio_stream_playing(3)"
name: "al_set_audio_stream_playing"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_audio_stream_playing/"
description: "al_set_audio_stream_playing – Allegro 5 API"
---

<p>al_set_audio_stream_playing – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_audio_stream_playing(ALLEGRO_AUDIO_STREAM *stream, bool val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Change whether the stream is playing.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_get_audio_stream_playing(3alleg5)</p>
