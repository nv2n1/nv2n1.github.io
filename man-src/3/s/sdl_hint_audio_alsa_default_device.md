---
title: "SDL_HINT_AUDIO_ALSA_DEFAULT_DEVICE(3)"
name: "sdl_hint_audio_alsa_default_device"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_alsa_default_device/"
description: "SDL_HINT_AUDIO_ALSA_DEFAULT_DEVICE – Specify the default ALSA audio device name."
---

<p>SDL_HINT_AUDIO_ALSA_DEFAULT_DEVICE – Specify the default ALSA audio device name.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_ALSA_DEFAULT_DEVICE "SDL_AUDIO_ALSA_DEFAULT_DEVICE"</code></pre><h2>DESCRIPTION</h2>
<p>This variable is a specific audio device to open when the &quot;default&quot; audio device is used.</p>
<p>This hint will be ignored when opening the default playback device if <b>SDL_HINT_AUDIO_ALSA_DEFAULT_PLAYBACK_DEVICE</b> is set, or when opening the default recording device if <b>SDL_HINT_AUDIO_ALSA_DEFAULT_RECORDING_DEVICE</b> is set.</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HINT_AUDIO_ALSA_DEFAULT_PLAYBACK_DEVICE</b>(3), <b>SDL_HINT_AUDIO_ALSA_DEFAULT_RECORDING_DEVICE</b>(3)</p>
