---
title: "al_set_audio_stream_gain(3)"
name: "al_set_audio_stream_gain"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_audio_stream_gain/"
description: "al_set_audio_stream_gain – Allegro 5 API"
---

<p>al_set_audio_stream_gain – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_audio_stream_gain(ALLEGRO_AUDIO_STREAM *stream, float val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the playback gain of the stream.</p>
<p>Returns true on success, false on failure. Will fail if the audio stream is attached directly to a voice.</p> <h2>SEE ALSO</h2>
<p>al_get_audio_stream_gain(3alleg5).</p>
