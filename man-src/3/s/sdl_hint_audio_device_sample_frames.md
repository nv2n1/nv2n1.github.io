---
title: "SDL_HINT_AUDIO_DEVICE_SAMPLE_FRAMES(3)"
name: "sdl_hint_audio_device_sample_frames"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_audio_device_sample_frames/"
description: "SDL_HINT_AUDIO_DEVICE_SAMPLE_FRAMES – A variable controlling device buffer size."
---

<p>SDL_HINT_AUDIO_DEVICE_SAMPLE_FRAMES – A variable controlling device buffer size.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUDIO_DEVICE_SAMPLE_FRAMES "SDL_AUDIO_DEVICE_SAMPLE_FRAMES"</code></pre><h2>DESCRIPTION</h2>
<p>This hint is an integer &gt; 0, that represents the size of the device's buffer in sample frames (stereo audio data in 16-bit format is 4 bytes per sample frame, for example).</p>
<p>SDL3 generally decides this value on behalf of the app, but if for some reason the app needs to dictate this (because they want either lower latency or higher throughput AND ARE WILLING TO DEAL WITH what that might require of the app), they can specify it.</p>
<p>SDL will try to accommodate this value, but there is no promise you'll get the buffer size requested. Many platforms won't honor this request at all, or might adjust it.</p>
<p>This hint should be set before an audio device is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
