---
title: "SDL_ResumeAudioDevice(3)"
name: "sdl_resumeaudiodevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_resumeaudiodevice/"
description: "SDL_ResumeAudioDevice – Use this function to unpause audio playback on a specified device."
---

<p>SDL_ResumeAudioDevice – Use this function to unpause audio playback on a specified device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_ResumeAudioDevice(SDL_AudioDeviceID devid);</code></pre><h2>DESCRIPTION</h2>
<p>This function unpauses audio processing for a given device that has previously been paused with <b>SDL_PauseAudioDevice</b>(). Once unpaused, any bound audio streams will begin to progress again, and audio can be generated.</p>
<p>Unlike in SDL2, audio devices start in an _unpaused_ state, since an app has to bind a stream before any audio will flow. Unpausing an unpaused device is a legal no-op.</p>
<p>Physical devices can not be paused or unpaused, only logical devices created through <b>SDL_OpenAudioDevice</b>() can be.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>a device opened by <b>SDL_OpenAudioDevice</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AudioDevicePaused</b>(3), <b>SDL_PauseAudioDevice</b>(3)</p>
