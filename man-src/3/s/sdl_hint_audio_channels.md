---
title: "SDL_HINT_AUDIO_CHANNELS(3)"
name: "sdl_hint_audio_channels"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_channels/"
description: "SDL_HINT_AUDIO_CHANNELS – A variable controlling the default audio channel count."
---

<p>SDL_HINT_AUDIO_CHANNELS – A variable controlling the default audio channel count.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_CHANNELS "SDL_AUDIO_CHANNELS"</code></pre><h2>DESCRIPTION</h2>
<p>If the application doesn't specify the audio channel count when opening the device, this hint can be used to specify a default channel count that will be used. This defaults to &quot;1&quot; for recording and &quot;2&quot; for playback devices.</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
