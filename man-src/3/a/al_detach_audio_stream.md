---
title: "al_detach_audio_stream(3)"
name: "al_detach_audio_stream"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_detach_audio_stream/"
description: "al_detach_audio_stream – Allegro 5 API"
---

<p>al_detach_audio_stream – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_detach_audio_stream(ALLEGRO_AUDIO_STREAM *stream)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Detach the stream from whatever it’s attached to, if anything.</p> <h2>SEE ALSO</h2>
<p>al_attach_audio_stream_to_mixer(3alleg5), al_attach_audio_stream_to_voice(3alleg5), al_get_audio_stream_attached(3alleg5).</p>
