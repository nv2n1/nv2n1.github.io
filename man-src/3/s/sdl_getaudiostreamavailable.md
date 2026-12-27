---
title: "SDL_GetAudioStreamAvailable(3)"
name: "sdl_getaudiostreamavailable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiostreamavailable/"
description: "SDL_GetAudioStreamAvailable – Get the number of converted/resampled bytes available."
---

<p>SDL_GetAudioStreamAvailable – Get the number of converted/resampled bytes available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
int SDL_GetAudioStreamAvailable(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The stream may be buffering data behind the scenes until it has enough to resample correctly, so this number might be lower than what you expect, or even be zero. Add more data or flush the stream if you need the data now.</p>
<p>If the stream has so much data that it would overflow an int, the return value is clamped to a maximum value, but no queued data is lost; if there are gigabytes of data queued, the app might need to read some of it with <b>SDL_GetAudioStreamData</b> before this function's return value is no longer clamped.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of converted/resampled bytes available or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAudioStreamData</b>(3), <b>SDL_PutAudioStreamData</b>(3)</p>
