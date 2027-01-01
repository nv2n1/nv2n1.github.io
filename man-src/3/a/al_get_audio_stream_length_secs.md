---
title: "al_get_audio_stream_length_secs(3)"
name: "al_get_audio_stream_length_secs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_audio_stream_length_secs/"
description: "al_get_audio_stream_length_secs – Allegro 5 API"
---

<p>al_get_audio_stream_length_secs – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
double al_get_audio_stream_length_secs(ALLEGRO_AUDIO_STREAM *stream)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the length of the stream in seconds, if known. Otherwise returns zero.</p>
<p>Currently this can only be called on streams created with al_load_audio_stream(3alleg5), al_play_audio_stream(3alleg5), al_load_audio_stream_f(3alleg5) or al_play_audio_stream_f(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_get_audio_stream_position_secs(3alleg5)</p>
