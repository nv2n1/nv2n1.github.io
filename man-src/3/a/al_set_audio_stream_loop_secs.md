---
title: "al_set_audio_stream_loop_secs(3)"
name: "al_set_audio_stream_loop_secs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_audio_stream_loop_secs/"
description: "al_set_audio_stream_loop_secs – Allegro 5 API"
---

<p>al_set_audio_stream_loop_secs – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_audio_stream_loop_secs(ALLEGRO_AUDIO_STREAM *stream,
   double start, double end)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the loop points for the stream in seconds. Currently this can only be called on streams created with al_load_audio_stream(3alleg5), al_play_audio_stream(3alleg5), al_load_audio_stream_f(3alleg5) or al_play_audio_stream_f(3alleg5).</p>
