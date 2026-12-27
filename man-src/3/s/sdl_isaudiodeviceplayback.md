---
title: "SDL_IsAudioDevicePlayback(3)"
name: "sdl_isaudiodeviceplayback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isaudiodeviceplayback/"
description: "SDL_IsAudioDevicePlayback – Determine if an audio device is a playback device (instead of recording)."
---

<p>SDL_IsAudioDevicePlayback – Determine if an audio device is a playback device (instead of recording).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_IsAudioDevicePlayback(SDL_AudioDeviceID devid);</code></pre><h2>DESCRIPTION</h2>
<p>This function may return either true or false for invalid device IDs.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>the device ID to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if devid is a playback device, false if it is recording.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
