---
title: "SDL_HINT_AUDIO_FREQUENCY(3)"
name: "sdl_hint_audio_frequency"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_frequency/"
description: "SDL_HINT_AUDIO_FREQUENCY – A variable controlling the default audio frequency."
---

<p>SDL_HINT_AUDIO_FREQUENCY – A variable controlling the default audio frequency.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_FREQUENCY "SDL_AUDIO_FREQUENCY"</code></pre><h2>DESCRIPTION</h2>
<p>If the application doesn't specify the audio frequency when opening the device, this hint can be used to specify a default frequency that will be used. This defaults to &quot;44100&quot;.</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
