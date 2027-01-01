---
title: "al_set_audio_stream_pan(3)"
name: "al_set_audio_stream_pan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_audio_stream_pan/"
description: "al_set_audio_stream_pan – Allegro 5 API"
---

<p>al_set_audio_stream_pan – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_audio_stream_pan(ALLEGRO_AUDIO_STREAM *stream, float val)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the pan value on an audio stream. A value of -1.0 means to play the stream only through the left speaker; +1.0 means only through the right speaker; 0.0 means the sample is centre balanced. A special value ALLEGRO_AUDIO_PAN_NONE(3alleg5) disables panning and plays the stream at its original level. This will be louder than a pan value of 0.0.</p>
<p>Returns true on success, false on failure. Will fail if the audio stream is attached directly to a voice.</p> <h2>SEE ALSO</h2>
<p>al_get_audio_stream_pan(3alleg5), ALLEGRO_AUDIO_PAN_NONE(3alleg5)</p>
