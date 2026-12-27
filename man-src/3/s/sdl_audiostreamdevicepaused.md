---
title: "SDL_AudioStreamDevicePaused(3)"
name: "sdl_audiostreamdevicepaused"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audiostreamdevicepaused/"
description: "SDL_AudioStreamDevicePaused – Use this function to query if an audio device associated with a stream is paused."
---

<p>SDL_AudioStreamDevicePaused – Use this function to query if an audio device associated with a stream is paused.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_AudioStreamDevicePaused(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>Unlike in SDL2, audio devices start in an _unpaused_ state, since an app has to bind a stream before any audio will flow.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream associated with the audio device to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if device is valid and paused, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PauseAudioStreamDevice</b>(3), <b>SDL_ResumeAudioStreamDevice</b>(3)</p>
