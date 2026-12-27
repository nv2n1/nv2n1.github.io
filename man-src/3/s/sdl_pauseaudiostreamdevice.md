---
title: "SDL_PauseAudioStreamDevice(3)"
name: "sdl_pauseaudiostreamdevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pauseaudiostreamdevice/"
description: "SDL_PauseAudioStreamDevice – Use this function to pause audio playback on the audio device associated with an audio stream."
---

<p>SDL_PauseAudioStreamDevice – Use this function to pause audio playback on the audio device associated with an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_PauseAudioStreamDevice(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>This function pauses audio processing for a given device. Any bound audio streams will not progress, and no audio will be generated. Pausing one device does not prevent other unpaused devices from running.</p>
<p>Pausing a device can be useful to halt all audio without unbinding all the audio streams. This might be useful while a game is paused, or a level is loading, etc.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream associated with the audio device to pause.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ResumeAudioStreamDevice</b>(3)</p>
