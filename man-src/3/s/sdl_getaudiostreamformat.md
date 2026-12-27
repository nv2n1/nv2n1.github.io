---
title: "SDL_GetAudioStreamFormat(3)"
name: "sdl_getaudiostreamformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getaudiostreamformat/"
description: "SDL_GetAudioStreamFormat – Query the current format of an audio stream."
---

<p>SDL_GetAudioStreamFormat – Query the current format of an audio stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_GetAudioStreamFormat(SDL_AudioStream *stream, SDL_AudioSpec *src_spec, SDL_AudioSpec *dst_spec);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>stream</i></dt> 
<dd>the <b>SDL_AudioStream</b> to query.</dd> 
<dt><i>src_spec</i></dt> 
<dd>where to store the input audio format; ignored if NULL.</dd> 
<dt><i>dst_spec</i></dt> 
<dd>where to store the output audio format; ignored if NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as it holds a stream-specific mutex while running.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAudioStreamFormat</b>(3)</p>
