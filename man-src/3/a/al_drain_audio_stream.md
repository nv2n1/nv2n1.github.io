---
title: "al_drain_audio_stream(3)"
name: "al_drain_audio_stream"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_drain_audio_stream/"
description: "al_drain_audio_stream – Allegro 5 API"
---

<p>al_drain_audio_stream – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_drain_audio_stream(ALLEGRO_AUDIO_STREAM *stream)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>You should call this to finalise an audio stream that you will no longer be feeding, to wait for all pending buffers to finish playing. The stream’s playing state will change to false.</p> <h2>SEE ALSO</h2>
<p>al_destroy_audio_stream(3alleg5)</p>
