---
title: "al_load_audio_stream(3)"
name: "al_load_audio_stream"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_audio_stream/"
description: "al_load_audio_stream – Allegro 5 API"
---

<p>al_load_audio_stream – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
ALLEGRO_AUDIO_STREAM *al_load_audio_stream(const char *filename,
   size_t buffer_count, unsigned int samples)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Loads an audio file from disk as it is needed.</p>
<p>Unlike regular streams, the one returned by this function need not be fed by the user; the library will automatically read more of the file as it is needed. The stream will contain <i>buffer_count</i> buffers with <i>samples</i> samples.</p>
<p>The audio stream will start in the playing state. It should be attached to a voice or mixer to generate any output. See ALLEGRO_AUDIO_STREAM(3alleg5) for more details.</p>
<p>Returns the stream on success, NULL on failure.</p> <p><i>Note:</i> the allegro_audio library does not support any audio file formats by default. You must use the allegro_acodec addon, or register your own format handler.</p> <h2>SEE ALSO</h2>
<p>al_load_audio_stream_f(3alleg5), al_register_audio_stream_loader(3alleg5), al_init_acodec_addon(3alleg5)</p>
