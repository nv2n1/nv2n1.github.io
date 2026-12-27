---
title: "SDL_HINT_AUDIO_DISK_TIMESCALE(3)"
name: "sdl_hint_audio_disk_timescale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_disk_timescale/"
description: "SDL_HINT_AUDIO_DISK_TIMESCALE – A variable controlling the audio rate when using the disk audio driver."
---

<p>SDL_HINT_AUDIO_DISK_TIMESCALE – A variable controlling the audio rate when using the disk audio driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_DISK_TIMESCALE "SDL_AUDIO_DISK_TIMESCALE"</code></pre><h2>DESCRIPTION</h2>
<p>The disk audio driver normally simulates real-time for the audio rate that was specified, but you can use this variable to adjust this rate higher or lower down to 0. The default value is &quot;1.0&quot;.</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
