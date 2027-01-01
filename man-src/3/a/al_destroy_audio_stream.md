---
title: "al_destroy_audio_stream(3)"
name: "al_destroy_audio_stream"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_audio_stream/"
description: "al_destroy_audio_stream – Allegro 5 API"
---

<p>al_destroy_audio_stream – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void al_destroy_audio_stream(ALLEGRO_AUDIO_STREAM *stream)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroy an audio stream which was created with al_create_audio_stream(3alleg5) or al_load_audio_stream(3alleg5).</p> <p><i>Note:</i> If the stream is still attached to a mixer or voice, al_detach_audio_stream(3alleg5) is automatically called on it first.</p> <h2>SEE ALSO</h2>
<p>al_drain_audio_stream(3alleg5).</p>
