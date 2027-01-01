---
title: "al_get_audio_stream_fragment(3)"
name: "al_get_audio_stream_fragment"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_audio_stream_fragment/"
description: "al_get_audio_stream_fragment – Allegro 5 API"
---

<p>al_get_audio_stream_fragment – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
void *al_get_audio_stream_fragment(const ALLEGRO_AUDIO_STREAM *stream)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>When using Allegro’s audio streaming, you will use this function to continuously provide new sample data to a stream.</p>
<p>If the stream is ready for new data, the function will return the address of an internal buffer to be filled with audio data. The length and format of the buffer are specified with al_create_audio_stream(3alleg5) or can be queried with the various functions described here. Once the buffer is filled, you must signal this to Allegro by passing the buffer to al_set_audio_stream_fragment(3alleg5).</p>
<p>If the stream is not ready for new data, the function will return NULL.</p> <p><i>Note:</i> If you listen to events from the stream, an ALLEGRO_EVENT_AUDIO_STREAM_FRAGMENT(3alleg5) event will be generated whenever a new fragment is ready. However, getting an event is <i>not</i> a guarantee that al_get_audio_stream_fragment(3alleg5) will not return NULL, so you still must check for it.</p> <h2>SEE ALSO</h2>
<p>al_set_audio_stream_fragment(3alleg5), al_get_audio_stream_event_source(3alleg5), al_get_audio_stream_frequency(3alleg5), al_get_audio_stream_channels(3alleg5), al_get_audio_stream_depth(3alleg5), al_get_audio_stream_length(3alleg5)</p>
