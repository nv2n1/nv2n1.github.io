---
title: "SDL_GetAudioStreamDevice(3)"
name: "sdl_getaudiostreamdevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiostreamdevice/"
description: "SDL_GetAudioStreamDevice – Query an audio stream for its currently-bound device."
---

<p>SDL_GetAudioStreamDevice – Query an audio stream for its currently-bound device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
SDL_AudioDeviceID SDL_GetAudioStreamDevice(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>This reports the logical audio device that an audio stream is currently bound to.</p>
<p>If not bound, or invalid, this returns zero, which is not a valid device ID.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the bound audio device, or 0 if not bound or invalid.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BindAudioStream</b>(3), <b>SDL_BindAudioStreams</b>(3)</p>
