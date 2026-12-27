---
title: "SDL_ResumeAudioStreamDevice(3)"
name: "sdl_resumeaudiostreamdevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_resumeaudiostreamdevice/"
description: "SDL_ResumeAudioStreamDevice – Use this function to unpause audio playback on the audio device associated with an audio stream."
---

<p>SDL_ResumeAudioStreamDevice – Use this function to unpause audio playback on the audio device associated with an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_ResumeAudioStreamDevice(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>This function unpauses audio processing for a given device that has previously been paused. Once unpaused, any bound audio streams will begin to progress again, and audio can be generated.</p>
<p><b>SDL_OpenAudioDeviceStream</b> opens audio devices in a paused state, so this function call is required for audio playback to begin on such devices.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream associated with the audio device to resume.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PauseAudioStreamDevice</b>(3)</p>
