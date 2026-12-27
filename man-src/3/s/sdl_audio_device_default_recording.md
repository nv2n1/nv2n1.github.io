---
title: "SDL_AUDIO_DEVICE_DEFAULT_RECORDING(3)"
name: "sdl_audio_device_default_recording"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audio_device_default_recording/"
description: "SDL_AUDIO_DEVICE_DEFAULT_RECORDING – A value used to request a default recording audio device."
---

<p>SDL_AUDIO_DEVICE_DEFAULT_RECORDING – A value used to request a default recording audio device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
#define SDL_AUDIO_DEVICE_DEFAULT_RECORDING ((SDL_AudioDeviceID) 0xFFFFFFFEu)</code></pre><h2>DESCRIPTION</h2>
<p>Several functions that require an <b>SDL_AudioDeviceID</b> will accept this value to signify the app just wants the system to choose a default device instead of the app providing a specific one.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
