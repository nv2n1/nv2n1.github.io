---
title: "SDL_ClearAudioStream(3)"
name: "sdl_clearaudiostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clearaudiostream/"
description: "SDL_ClearAudioStream – Clear any pending data in the stream."
---

<p>SDL_ClearAudioStream – Clear any pending data in the stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_ClearAudioStream(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>This drops any queued data, so there will be nothing to read from the stream until more is added.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to clear.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAudioStreamAvailable</b>(3), <b>SDL_GetAudioStreamData</b>(3), <b>SDL_GetAudioStreamQueued</b>(3), <b>SDL_PutAudioStreamData</b>(3)</p>
