---
title: "al_set_audio_stream_playmode(3)"
name: "al_set_audio_stream_playmode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_audio_stream_playmode/"
description: "al_set_audio_stream_playmode – Allegro 5 API"
---

<p>al_set_audio_stream_playmode – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_audio_stream_playmode(ALLEGRO_AUDIO_STREAM *stream,
   ALLEGRO_PLAYMODE val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the playback mode of the stream.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_PLAYMODE(3alleg5), al_get_audio_stream_playmode(3alleg5).</p>
