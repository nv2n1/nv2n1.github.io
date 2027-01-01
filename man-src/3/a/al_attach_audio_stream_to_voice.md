---
title: "al_attach_audio_stream_to_voice(3)"
name: "al_attach_audio_stream_to_voice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_attach_audio_stream_to_voice/"
description: "al_attach_audio_stream_to_voice – Allegro 5 API"
---

<p>al_attach_audio_stream_to_voice – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_attach_audio_stream_to_voice(ALLEGRO_AUDIO_STREAM *stream,
   ALLEGRO_VOICE *voice)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Attaches an audio stream to a voice. The same rules as al_attach_sample_instance_to_voice(3alleg5) apply. This may fail if the driver can’t create a voice with the buffer count and buffer size the stream uses.</p>
<p>An audio stream attached directly to a voice has a number of limitations: The audio stream plays immediately and cannot be stopped. The stream position, speed, gain and panning cannot be changed. At this time, we don’t recommend attaching audio streams directly to voices. Use a mixer inbetween.</p>
<p>Returns true on success, false on failure.</p> <h2>SEE ALSO</h2>
<p>al_detach_voice(3alleg5), al_voice_has_attachments(3alleg5)</p>
