---
title: "al_play_audio_stream_f(3)"
name: "al_play_audio_stream_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_play_audio_stream_f/"
description: "al_play_audio_stream_f – Allegro 5 API"
---

<p>al_play_audio_stream_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_AUDIO_STREAM *al_play_audio_stream_f(ALLEGRO_FILE *fp, const char *ident)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Loads and plays an audio file from ALLEGRO_FILE(3alleg5) stream, streaming it is needed. This API can only play one audio stream at a time. This requires a default mixer to be set, which is typically done via al_reserve_samples(3alleg5), but can also be done via al_set_default_mixer(3alleg5).</p>
<p>The file type is determined by the passed `ident' parameter, which is a file name extension including the leading dot.</p>
<p>Returns the stream on success, NULL on failure. You must not destroy the returned stream, it will be automatically destroyed when the addon is shut down. On success the file should be considered owned by the audio stream, and will be closed when the audio stream is destroyed. On failure the file will be closed.</p> <p><i>Note:</i> the allegro_audio library does not support any audio file formats by default. You must use the allegro_acodec addon, or register your own format handler.</p> <h2>SEE ALSO</h2>
<p>al_play_audio_stream(3alleg5), al_load_audio_stream_f(3alleg5)</p> <h2>SINCE</h2>
<p>5.2.8</p> <p><i>[Unstable API]:</i> New API.</p>
