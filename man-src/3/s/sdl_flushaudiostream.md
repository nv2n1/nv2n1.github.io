---
title: "SDL_FlushAudioStream(3)"
name: "sdl_flushaudiostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flushaudiostream/"
description: "SDL_FlushAudioStream – Tell the stream that you're done sending data, and anything being buffered should be converted/resampled and made available immediately."
---

<p>SDL_FlushAudioStream – Tell the stream that you're done sending data, and anything being buffered should be converted/resampled and made available immediately.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_FlushAudioStream(SDL_AudioStream *stream);</code></pre><h2>DESCRIPTION</h2>
<p>It is legal to add more data to a stream after flushing, but there may be audio gaps in the output. Generally this is intended to signal the end of input, so the complete output becomes available.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the audio stream to flush.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PutAudioStreamData</b>(3)</p>
