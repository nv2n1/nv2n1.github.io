---
title: "SDL_PauseAudioDevice(3)"
name: "sdl_pauseaudiodevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pauseaudiodevice/"
description: "SDL_PauseAudioDevice – Use this function to pause audio playback on a specified device."
---

<p>SDL_PauseAudioDevice – Use this function to pause audio playback on a specified device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_PauseAudioDevice(SDL_AudioDeviceID devid);</code></pre><h2>DESCRIPTION</h2>
<p>This function pauses audio processing for a given device. Any bound audio streams will not progress, and no audio will be generated. Pausing one device does not prevent other unpaused devices from running.</p>
<p>Unlike in SDL2, audio devices start in an _unpaused_ state, since an app has to bind a stream before any audio will flow. Pausing a paused device is a legal no-op.</p>
<p>Pausing a device can be useful to halt all audio without unbinding all the audio streams. This might be useful while a game is paused, or a level is loading, etc.</p>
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
<p><b>SDL_ResumeAudioDevice</b>(3), <b>SDL_AudioDevicePaused</b>(3)</p>
