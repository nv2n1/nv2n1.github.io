---
title: "ALLEGRO_AUDIO_RECORDER_EVENT(3)"
name: "allegro_audio_recorder_event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_audio_recorder_event/"
description: "ALLEGRO_AUDIO_RECORDER_EVENT – Allegro 5 API"
---

<p>ALLEGRO_AUDIO_RECORDER_EVENT – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
typedef struct ALLEGRO_AUDIO_RECORDER_EVENT ALLEGRO_AUDIO_RECORDER_EVENT;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Structure that holds the audio recorder event data. Every event type will contain:</p>
<dl> 
<dt>•</dt> 
<dd>.source: pointer to the audio recorder</dd>
</dl>
<p>The following will be available depending on the event type:</p>
<dl> 
<dt>•</dt> 
<dd>.buffer: pointer to buffer containing the audio samples</dd> 
<dt>•</dt> 
<dd>.samples: number of samples (not bytes) that are available</dd>
</dl>
<p>Since 5.1.1</p> <h2>SEE ALSO</h2>
<p>al_get_audio_recorder_event(3alleg5)</p> <p><i>[Unstable API]:</i> The API may need a slight redesign.</p>
