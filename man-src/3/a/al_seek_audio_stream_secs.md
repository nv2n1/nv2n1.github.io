---
title: "al_seek_audio_stream_secs(3)"
name: "al_seek_audio_stream_secs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_seek_audio_stream_secs/"
description: "al_seek_audio_stream_secs – Allegro 5 API"
---

<p>al_seek_audio_stream_secs – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_seek_audio_stream_secs(ALLEGRO_AUDIO_STREAM *stream, double time)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the streaming file playing position to time. Returns true on success. Currently this can only be called on streams created with al_load_audio_stream(3alleg5), al_play_audio_stream(3alleg5), al_load_audio_stream_f(3alleg5) or al_play_audio_stream_f(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_get_audio_stream_position_secs(3alleg5), al_get_audio_stream_length_secs(3alleg5)</p>
