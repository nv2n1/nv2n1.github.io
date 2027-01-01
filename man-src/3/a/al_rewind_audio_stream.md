---
title: "al_rewind_audio_stream(3)"
name: "al_rewind_audio_stream"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_rewind_audio_stream/"
description: "al_rewind_audio_stream – Allegro 5 API"
---

<p>al_rewind_audio_stream – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_rewind_audio_stream(ALLEGRO_AUDIO_STREAM *stream)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the streaming file playing position to the beginning. Returns true on success. Currently this can only be called on streams created with al_load_audio_stream(3alleg5), al_play_audio_stream(3alleg5), al_load_audio_stream_f(3alleg5) or al_play_audio_stream_f(3alleg5).</p>
