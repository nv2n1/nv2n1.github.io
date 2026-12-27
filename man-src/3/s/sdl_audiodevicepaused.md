---
title: "SDL_AudioDevicePaused(3)"
name: "sdl_audiodevicepaused"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audiodevicepaused/"
description: "SDL_AudioDevicePaused – Use this function to query if an audio device is paused."
---

<p>SDL_AudioDevicePaused – Use this function to query if an audio device is paused.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_AudioDevicePaused(SDL_AudioDeviceID devid);</code></pre><h2>DESCRIPTION</h2>
<p>Unlike in SDL2, audio devices start in an _unpaused_ state, since an app has to bind a stream before any audio will flow.</p>
<p>Physical devices can not be paused or unpaused, only logical devices created through <b>SDL_OpenAudioDevice</b>() can be. Physical and invalid device IDs will report themselves as unpaused here.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>a device opened by <b>SDL_OpenAudioDevice</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if device is valid and paused, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PauseAudioDevice</b>(3), <b>SDL_ResumeAudioDevice</b>(3)</p>
